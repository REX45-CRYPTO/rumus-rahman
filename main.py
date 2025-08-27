import itertools
import os
import time
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.prompt import Prompt, IntPrompt
from rich.layout import Layout
from rich.live import Live
from rich.align import Align

# Inisialisasi Rich Console
console = Console()

# Tabel mistik dari rumus lo
mistik_baru = {0: 8, 1: 7, 2: 6, 3: 9, 4: 5}
mistik_lama = {0: 1, 2: 5, 3: 8, 4: 7, 6: 9}

# Shio kuat 2025
shio_kuat = {2, 5, 8}

# Tabel ekor abadi sederhana
tabel_ekor_abadi = {
    0: [4, 6, 8, 1, 3, 7],
    1: [3, 5, 9, 2, 4, 8],
    2: [0, 6, 4, 7, 5, 9],
    3: [1, 7, 2, 8, 9, 0],
    4: [0, 2, 6, 1, 5, 9],
    5: [1, 3, 6, 4, 0, 2],
    6: [0, 4, 8, 1, 7, 9],
    7: [1, 3, 5, 2, 4, 8],
    8: [0, 6, 4, 7, 5, 9],
    9: [1, 5, 7, 0, 2, 6]
}

# Fungsi variasi digit pake mistik
def variasi_digit(d):
    digit = int(d)
    hasil = {digit}
    if digit in mistik_baru:
        hasil.add(mistik_baru[digit])
    if digit in mistik_lama:
        hasil.add(mistik_lama[digit])
    return hasil

# Fungsi hitung sum AS + Kepala dan variasi mistiknya
def sum_as_kepala(angka_naik):
    as_ = int(angka_naik[0])
    kepala = int(angka_naik[1])
    sum_h = (as_ + kepala) % 10
    return list(variasi_digit(str(sum_h)))

# Fungsi hitung ekor mati pake tesson
def hitung_ekor_mati(ekor):
    tesson = ekor % 10
    tesson_indeks = (tesson * 2) + 1
    ekor_mati = (tesson_indeks - 1) % 10
    return ekor_mati

# Fungsi filter hindari ekor mati
def filter_ekor_mati(angka_list, ekor_mati):
    return [angka for angka in angka_list if int(angka) != ekor_mati]

# Fungsi filter shio kuat
def filter_shio_kuat(angka_list):
    shio_match = [a for a in angka_list if int(a) in shio_kuat]
    non_shio = [a for a in angka_list if int(a) not in shio_kuat]
    return shio_match + non_shio

# Fungsi filter paito dominan
def filter_paito_dominan(angka_list):
    genap = [a for a in angka_list if int(a) % 2 == 0]
    ganjil = [a for a in angka_list if int(a) % 2 == 1]
    count_ambil = 6
    count_genap = int(count_ambil * 0.7)
    count_ganjil = count_ambil - count_genap
    return genap[:count_genap] + ganjil[:count_ganjil]

# Fungsi utama: generate 6 angka jitu dari 4 angka input
def generate_pola_tarung_jitu(angka_naik):
    # Ambil ekor terakhir buat tabel abadi dan tesson
    ekor_terakhir = int(angka_naik[3])
    possible_ekor = tabel_ekor_abadi.get(ekor_terakhir, [])

    # Kumpul semua kandidat
    freq = {}
    for angka in angka_naik:
        variasi = variasi_digit(angka)
        for v in variasi:
            freq[v] = freq.get(v, 0) + 1

    # Tambah dari sum H
    sum_variasi = sum_as_kepala(angka_naik)
    for v in sum_variasi:
        freq[int(v)] = freq.get(int(v), 0) + 1

    # Tambah dari tabel ekor abadi
    for e in possible_ekor:
        freq[e] = freq.get(e, 0) + 1

    # Urut berdasar frekuensi tinggi
    sorted_freq = sorted(freq.items(), key=lambda x: x[1], reverse=True)
    top_ang = [str(item[0]) for item in sorted_freq]

    # Hitung tesson ekor mati
    ekor_mati = hitung_ekor_mati(ekor_terakhir)

    # Filter tesson
    top_ang = filter_ekor_mati(top_ang, ekor_mati)
    
    # Filter shio kuat
    top_ang = filter_shio_kuat(top_ang)
    
    # Filter paito dominan
    top_ang = filter_paito_dominan(top_ang)

    # Pastiin tepat 6 angka unik
    pool_tambahan = [2, 5, 8, 4, 6, 0, 1, 3, 7, 9]
    tambahan = [d for d in pool_tambahan if str(d) not in top_ang]
    i = 0
    while len(top_ang) < 6 and i < len(tambahan):
        top_ang.append(str(tambahan[i]))
        i += 1

    return sorted(set(top_ang[:6]))

# Fungsi untuk menampilkan banner
def display_banner():
    console.clear()
    banner_text = """
[bold yellow]╔══════════════════════════════════════════════════════════════╗[/bold yellow]
[bold yellow]║[/bold yellow]    __  __            _____         _____               _   [bold yellow]║[/bold yellow]
[bold yellow]║[/bold yellow]   |  \/  |          |_   _|       |_   _|             | |  [bold yellow]║[/bold yellow]
[bold yellow]║[/bold yellow]   | \  / | ___ _ __   | | _____ __  | |_ __ __ _ _ __ | |_ [bold yellow]║[/bold yellow]
[bold yellow]║[/bold yellow]   | |\/| |/ _ \ '_ \  | |/ _ \ '_ \ | | '__/ _` | '_ \| __|[bold yellow]║[/bold yellow]
[bold yellow]║[/bold yellow]   | |  | |  __/ | | | | |  __/ | | || | | | (_| | | | | |_ [bold yellow]║[/bold yellow]
[bold yellow]║[/bold yellow]   \_|  |_/\___|_| |_|\_/\___|_| |_|\_/_|  \__,_|_| |_|\__|[bold yellow]║[/bold yellow]
[bold yellow]║[/bold yellow]                                                             [bold yellow]║[/bold yellow]
[bold yellow]║[/bold yellow]         [bold cyan]PREDIKSI 6 ANGKA TARUNG JITU TOGEL[/bold cyan]               [bold yellow]║[/bold yellow]
[bold yellow]╚══════════════════════════════════════════════════════════════╝[/bold yellow]
    """
    console.print(banner_text)
    console.print("\n")

# Fungsi untuk animasi loading
def show_loading_animation():
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console,
    ) as progress:
        task = progress.add_task("[cyan]Menghitung prediksi...", total=None)
        time.sleep(2)
        progress.update(task, advance=100)

# Fungsi untuk menampilkan hasil dalam tabel
def display_result(angka_input, hasil_prediksi):
    table = Table(title=f"[bold green]Hasil Prediksi dari {angka_input}[/bold green]")
    table.add_column("No", style="cyan", justify="center")
    table.add_column("Angka Jitu", style="yellow", justify="center")
    
    for i, angka in enumerate(hasil_prediksi, 1):
        table.add_row(str(i), f"[bold red]{angka}[/bold red]")
    
    console.print(table)

# Fungsi untuk menampilkan menu utama
def display_menu():
    console.print("\n")
    menu_text = """
[bold magenta]MENU PILIHAN:[/bold magenta]
[1] [green]Prediksi Angka Baru[/green]
[2] [blue]Lihat Riwayat Prediksi[/blue]
[3] [yellow]Petunjuk Penggunaan[/yellow]
[4] [red]Keluar[/red]
    """
    console.print(Panel(menu_text, title="[bold white]Menu Utama[/bold white]", border_style="bright_blue"))

# Fungsi untuk petunjuk penggunaan
def show_instructions():
    instructions = """
[bold cyan]CARA PENGGUNAAN:[/bold cyan]
1. Input 4 digit angka togel sebelumnya (contoh: 5287)
2. Sistem akan otomatis menghitung berdasarkan:
   [yellow]•[/yellow] Tabel mistik lama & baru
   [yellow]•[/yellow] Shio kuat 2025
   [yellow]•[/yellow] Tabel ekor abadi
   [yellow]•[/yellow] Filter tesson & paito
3. Hasil akan muncul 6 angka jitu untuk tarung
4. Gunakan dengan bijak dan bertanggung jawab
    """
    console.print(Panel(instructions, title="[bold white]Petunjuk[/bold white]", border_style="green"))

# Fungsi utama program
def main():
    riwayat_prediksi = []
    
    while True:
        display_banner()
        display_menu()
        
        pilihan = Prompt.ask(
            "\n[bold cyan]Pilih menu[/bold cyan]",
            choices=["1", "2", "3", "4"],
            default="1"
        )
        
        if pilihan == "1":
            console.print("\n")
            angka_input = Prompt.ask(
                "[bold green]Masukkan 4 digit angka togel[/bold green]",
                default="5287"
            )
            
            if len(angka_input) != 4 or not angka_input.isdigit():
                console.print("[bold red]❌ Input harus 4 digit angka![/bold red]")
                time.sleep(2)
                continue
            
            show_loading_animation()
            hasil = generate_pola_tarung_jitu(angka_input)
            riwayat_prediksi.append((angka_input, hasil))
            
            display_result(angka_input, hasil)
            
            lanjut = Prompt.ask(
                "\n[bold cyan]Lanjut?[/bold cyan]",
                choices=["y", "n"],
                default="y"
            )
            if lanjut.lower() != 'y':
                break
                
        elif pilihan == "2":
            if not riwayat_prediksi:
                console.print("[yellow]Belum ada riwayat prediksi[/yellow]")
            else:
                table = Table(title="[bold blue]Riwayat Prediksi[/bold blue]")
                table.add_column("Input", style="cyan")
                table.add_column("Hasil", style="yellow")
                
                for inp, hasil in riwayat_prediksi[-5:]:  # Tampilkan 5 terakhir
                    table.add_row(inp, ", ".join(hasil))
                
                console.print(table)
                input("\nTekan Enter untuk kembali...")
                
        elif pilihan == "3":
            show_instructions()
            input("\nTekan Enter untuk kembali...")
            
        elif pilihan == "4":
            console.print("[bold red]Terima kasih! Sampai jumpa![/bold red]")
            break

# Jalankan program
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[bold red]Program dihentikan![/bold red]")
