# File scartati — blocco di rete del 10 ottobre 2026

Due JSON di doppia codifica prodotti sotto il blocco di egress della sessione cloud
(vedi `../blocco_rete_sessione_cloud.md`).

Tutti i campi sostanziali valgono `nr` e `confidenza = bassa`: **non sono osservazioni
su Milano e Perugia, sono l'impronta del nostro proxy.** Il campo `ostacoli_tecnici`
contiene `blocco_egress_sandbox`, valore fuori dall'enum del codebook, inventato
dall'agente per segnalare il problema.

Stanno qui e non in `verifica/` perche' `scripts/affidabilita.py` seleziona i file per
prefisso `doppia` del campo `coder`: dentro `verifica/` avrebbero fatto calcolare un
kappa su due comuni di rumore.

**Non reintrodurre in `verifica/`.** La doppia codifica di Milano e Perugia va rifatta
da zero in un ambiente con egress consentito.
