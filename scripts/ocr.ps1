# OCR di un PDF in scansione usando solo componenti di Windows.
#
# Serve perche' molte delibere comunali sono scansioni e pdftotext restituisce
# zero caratteri. Non richiede installazioni: usa Windows.Data.Pdf per
# rasterizzare le pagine e Windows.Media.Ocr per riconoscerle.
#
# Uso:
#   powershell -File scripts/ocr.ps1 -In <file.pdf> -Out <file.txt> [-MaxPagine 12]
#
# Limiti da dichiarare nel paper: l'OCR sbaglia sui nomi propri, sulle cifre
# e sulle parti manoscritte (numeri e date di protocollo sono spesso a mano).
# Il testo prodotto va usato per LEGGERE l'istruttoria, non per citare alla
# lettera senza un riscontro visivo.

param(
    [Parameter(Mandatory = $true)][string]$In,
    [Parameter(Mandatory = $true)][string]$Out,
    [int]$MaxPagine = 12,
    [int]$Larghezza = 2200
)

$ErrorActionPreference = 'Stop'

# In PowerShell 5.1 l'interoperabilita' WinRT non e' implicita: senza questo
# assembly [WindowsRuntimeSystemExtensions] non esiste e ogni chiamata
# asincrona fallisce con TypeNotFound.
Add-Type -AssemblyName System.Runtime.WindowsRuntime

$MetodoAwaiter = [WindowsRuntimeSystemExtensions].GetMethods() |
    Where-Object {
        $_.Name -eq 'GetAwaiter' -and $_.IsGenericMethodDefinition -and
        $_.GetParameters().Count -eq 1 -and
        $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1'
    } | Select-Object -First 1
if (-not $MetodoAwaiter) { throw 'Interoperabilita WinRT non disponibile' }

function Await($task, $tipo) {
    $aw = $MetodoAwaiter.MakeGenericMethod($tipo).Invoke($null, @($task))
    while (-not $aw.IsCompleted) { Start-Sleep -Milliseconds 40 }
    $aw.GetResult()
}

function AwaitVoid($task) {
    # RenderToStreamAsync restituisce IAsyncAction, non IAsyncOperation
    $m = [WindowsRuntimeSystemExtensions].GetMethods() |
        Where-Object {
            $_.Name -eq 'GetAwaiter' -and -not $_.IsGenericMethodDefinition -and
            $_.GetParameters().Count -eq 1
        } | Select-Object -First 1
    $aw = $m.Invoke($null, @($task))
    while (-not $aw.IsCompleted) { Start-Sleep -Milliseconds 40 }
    $aw.GetResult()
}

# tipi WinRT
[Windows.Data.Pdf.PdfDocument, Windows.Foundation, ContentType = WindowsRuntime] | Out-Null
[Windows.Media.Ocr.OcrEngine, Windows.Foundation, ContentType = WindowsRuntime] | Out-Null
[Windows.Storage.StorageFile, Windows.Foundation, ContentType = WindowsRuntime] | Out-Null
[Windows.Graphics.Imaging.BitmapDecoder, Windows.Foundation, ContentType = WindowsRuntime] | Out-Null
[Windows.Storage.Streams.InMemoryRandomAccessStream, Windows.Foundation, ContentType = WindowsRuntime] | Out-Null

$motore = [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()
if (-not $motore) { throw 'Nessun motore OCR disponibile per le lingue del profilo' }

$percorso = (Resolve-Path $In).Path
$file = Await ([Windows.Storage.StorageFile]::GetFileFromPathAsync($percorso)) ([Windows.Storage.StorageFile])
$pdf = Await ([Windows.Data.Pdf.PdfDocument]::LoadFromFileAsync($file)) ([Windows.Data.Pdf.PdfDocument])

$tot = [Math]::Min($pdf.PageCount, $MaxPagine)
Write-Host "  $([System.IO.Path]::GetFileName($In)): $($pdf.PageCount) pagine, ne leggo $tot a $Larghezza px"

# Il motore OCR di Windows rifiuta le immagini oltre MaxImageDimension, e su
# una tavola di grande formato la larghezza di 2200 px produce un'altezza che
# lo supera: "Image dimensions are too large!". Tre tavole del piano di Pesaro
# si erano perse cosi' -- e con $ErrorActionPreference = 'Stop' l'eccezione
# faceva perdere TUTTO il documento, non la singola pagina.
$MaxDim = 4000
try { $MaxDim = [int][Windows.Media.Ocr.OcrEngine]::MaxImageDimension } catch { }

$sb = New-Object System.Text.StringBuilder
$saltate = 0
for ($i = 0; $i -lt $tot; $i++) {
    $pagina = $pdf.GetPage($i)
    # La larghezza di partenza tiene conto delle proporzioni della pagina: si
    # riduce finche' anche il lato lungo sta nel limite del motore.
    $dim = $pagina.Size
    $largo = [Math]::Min($Larghezza, $MaxDim)
    if ($dim.Width -gt 0 -and $dim.Height -gt 0) {
        $rapporto = $dim.Height / $dim.Width
        if ($rapporto -gt 1) {
            $largo = [Math]::Min($largo, [int]($MaxDim / $rapporto))
        }
    }
    $fatto = $false
    foreach ($w in @($largo, [int]($largo * 0.6), [int]($largo * 0.35), 800)) {
        if ($w -lt 200) { continue }
        try {
            $flusso = New-Object Windows.Storage.Streams.InMemoryRandomAccessStream
            $opz = New-Object Windows.Data.Pdf.PdfPageRenderOptions
            $opz.DestinationWidth = [uint32]$w
            AwaitVoid ($pagina.RenderToStreamAsync($flusso, $opz))
            $dec = Await ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($flusso)) ([Windows.Graphics.Imaging.BitmapDecoder])
            $bmp = Await ($dec.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
            $ris = Await ($motore.RecognizeAsync($bmp)) ([Windows.Media.Ocr.OcrResult])
            [void]$sb.AppendLine("--- pagina $($i + 1) ---")
            [void]$sb.AppendLine($ris.Text)
            $flusso.Dispose()
            $fatto = $true
            break
        } catch {
            if ($flusso) { try { $flusso.Dispose() } catch { } }
        }
    }
    if (-not $fatto) {
        # La pagina si dichiara, non si perde in silenzio: chi legge il testo
        # deve sapere che li' manca qualcosa.
        [void]$sb.AppendLine("--- pagina $($i + 1) ---")
        [void]$sb.AppendLine("[OCR non riuscito su questa pagina]")
        $saltate++
    }
}
if ($saltate -gt 0) {
    Write-Host "  ATTENZIONE: $saltate pagine su $tot non riconosciute"
}

[System.IO.File]::WriteAllText($Out, $sb.ToString(), [System.Text.UTF8Encoding]::new($false))
$n = (Get-Item $Out).Length
Write-Host "  -> $Out ($n byte)"
