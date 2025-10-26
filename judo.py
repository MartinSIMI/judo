import streamlit as st
import datetime
import json


with open("judo_pasky_zkousky.json","r") as f:
    knihovna_pasku_zkousek = json.load(f)


nadpis = st.info("JUDO: ZKUŠEBNÍ ŘÁD PRO ŽÁKOVSKÉ STUPNĚ KYU")
vyber_pasek = st.pills("Jaký máš pásek?", options=knihovna_pasku_zkousek, selection_mode="single")
if vyber_pasek is not None:
    st.image(knihovna_pasku_zkousek[vyber_pasek]["pasek"])

    if vyber_pasek == "hnedy":
        st.success ("Gratujuji k 1KYU, hurá do DAN")

    elif vyber_pasek in ["modry", "zeleny", "oranzovo_zeleny", "oranzovy", "zluto_oranzovy", "zluty", "bilo_zluty"]:
        posledni_zkousky = st.date_input ("Zadej kdy jsi dělal naposledy zkoušky na obi", value=None)
        if posledni_zkousky is not None:
            aktualni_datum = datetime.datetime.now().date()
            jak_dlouho_od_pasku = (aktualni_datum-posledni_zkousky).days
            if jak_dlouho_od_pasku >= 182:
                st.warning("Můžeš na zkoušky")
                st.image (knihovna_pasku_zkousek [vyber_pasek] ["zkouska"])
            else:
                st.error (f"Vydrž ještě {182-jak_dlouho_od_pasku} dní")

    else:
        od_kdy_chodi = st.date_input ("Zadej od kdy chodíš na JUDO", value=None)
        if od_kdy_chodi is not None:
            aktualni_datum = datetime.datetime.now().date()
            jak_dlouho_chodi = (aktualni_datum-od_kdy_chodi).days
            if jak_dlouho_chodi >= 182:
                st.warning("Můžeš na zkoušky")
                st.image (knihovna_pasku_zkousek [vyber_pasek] ["zkouska"])
            else: 
                st.error (f"Musíš ještě chodit na tréninky, vydrž {182-jak_dlouho_chodi} dní")








