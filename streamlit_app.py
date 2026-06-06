
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Rental Mobil Sport Premium", layout="wide")

if "mobil" not in st.session_state:
    st.session_state.mobil = [
        "BMW M3 Competition 3000cc",
        "Mercedes-Benz C63 AMG 4000cc",
        "Audi RS5 Sportback 2900cc",
        "Lexus IS500 F Sport 5000cc",
        "Toyota GR Supra 3000cc",
        "BMW M5 Competition 4400cc",
        "Mercedes-Benz E63 AMG 4000cc",
        "Audi RS7 Sportback 4000cc",
        "Porsche Panamera GTS 4000cc",
        "Maserati Ghibli Trofeo 3800cc"
    ]

    st.session_state.harga = [
        2500000, 3500000, 3000000, 2800000, 3200000,
        4500000, 5000000, 4800000, 5500000, 6000000
    ]

    st.session_state.status = [True] * len(st.session_state.mobil)
    st.session_state.riwayat = []
    st.session_state.total_transaksi = 0
    st.session_state.total_pendapatan = 0

st.title("🚗 Rental Mobil Sport Premium Indonesia")

menu = st.sidebar.selectbox(
    "Pilih Menu",
    ["Daftar Mobil", "Sewa Mobil", "Kembalikan Mobil",
     "Cari Mobil", "Mobil Tersedia", "Mobil Disewa",
     "Riwayat Transaksi", "Statistik"]
)

if menu == "Daftar Mobil":
    data = []
    for i in range(len(st.session_state.mobil)):
        data.append({
            "No": i + 1,
            "Mobil": st.session_state.mobil[i],
            "Harga/Hari": f"Rp{st.session_state.harga[i]:,}",
            "Status": "Tersedia" if st.session_state.status[i] else "Disewa"
        })
    st.dataframe(pd.DataFrame(data), use_container_width=True)

elif menu == "Sewa Mobil":
    nomor = st.selectbox(
        "Pilih Mobil",
        range(len(st.session_state.mobil)),
        format_func=lambda x: st.session_state.mobil[x]
    )

    nama = st.text_input("Nama Penyewa")
    hari = st.number_input("Lama Sewa (Hari)", min_value=1, value=1)

    if st.button("Sewa Mobil"):
        if st.session_state.status[nomor]:
            total = st.session_state.harga[nomor] * hari
            st.session_state.status[nomor] = False
            st.session_state.total_transaksi += 1
            st.session_state.total_pendapatan += total

            st.session_state.riwayat.append(
                f"{nama} menyewa {st.session_state.mobil[nomor]} selama {hari} hari (Rp{total:,.0f})"
            )

            st.success("Mobil berhasil disewa")
            st.write("Total Bayar:", f"Rp{total:,.0f}")
        else:
            st.error("Mobil sedang disewa")

elif menu == "Kembalikan Mobil":
    nomor = st.selectbox(
        "Pilih Mobil",
        range(len(st.session_state.mobil)),
        format_func=lambda x: st.session_state.mobil[x]
    )

    if st.button("Kembalikan"):
        if not st.session_state.status[nomor]:
            st.session_state.status[nomor] = True
            st.success("Mobil berhasil dikembalikan")
        else:
            st.warning("Mobil tidak sedang disewa")

elif menu == "Cari Mobil":
    keyword = st.text_input("Masukkan Nama Mobil")

    if keyword:
        hasil = []
        for i in range(len(st.session_state.mobil)):
            if keyword.lower() in st.session_state.mobil[i].lower():
                hasil.append({
                    "Mobil": st.session_state.mobil[i],
                    "Harga": f"Rp{st.session_state.harga[i]:,}",
                    "Status": "Tersedia" if st.session_state.status[i] else "Disewa"
                })

        if hasil:
            st.dataframe(pd.DataFrame(hasil), use_container_width=True)
        else:
            st.warning("Mobil tidak ditemukan")

elif menu == "Mobil Tersedia":
    for i in range(len(st.session_state.mobil)):
        if st.session_state.status[i]:
            st.write(f"{i+1}. {st.session_state.mobil[i]}")

elif menu == "Mobil Disewa":
    for i in range(len(st.session_state.mobil)):
        if not st.session_state.status[i]:
            st.write(f"{i+1}. {st.session_state.mobil[i]}")

elif menu == "Riwayat Transaksi":
    if st.session_state.riwayat:
        for r in st.session_state.riwayat:
            st.write("•", r)
    else:
        st.info("Belum ada transaksi")

elif menu == "Statistik":
    tersedia = sum(st.session_state.status)
    disewa = len(st.session_state.status) - tersedia

    st.metric("Total Mobil", len(st.session_state.mobil))
    st.metric("Mobil Tersedia", tersedia)
    st.metric("Mobil Disewa", disewa)
    st.metric("Total Transaksi", st.session_state.total_transaksi)
    st.metric("Total Pendapatan", f"Rp{st.session_state.total_pendapatan:,.0f}")
