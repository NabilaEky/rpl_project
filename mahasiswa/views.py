from django.shortcuts import render, redirect
from .models import Mahasiswa
from django.contrib.auth.decorators import login_required 
from django.contrib import messages

def index(request):
    context = {
        'judul': 'Halo Mahasiswa',
        'deskripsi': 'Contoh halaman index menggunakan Django templates dan static files.'
    }
    return render(request, 'mahasiswa/index.html', context)

@login_required(login_url='/accounts/login/')
# kode menampilkan daftar mahasiswa
def daftar_mahasiswa(request):
    mahasiswas = Mahasiswa.objects.all()
    return render(request, 'mahasiswa/daftar.html', {'mahasiswas': mahasiswas})


def tambah_mahasiswa(request):
    error = ''
    if request.method == 'POST':
        nim = request.POST.get('nim', '').strip()
        nama = request.POST.get('nama', '').strip()
        programstudi = request.POST.get('programstudi', '').strip()
        angkatan = request.POST.get('angkatan', '').strip()

        # Validasi field wajib
        if not nim or not nama or not programstudi or not angkatan:
            error = "Semua field wajib diisi!"
        # Validasi NIM unik
        elif Mahasiswa.objects.filter(nim=nim).exists():
            error = "NIM sudah digunakan, masukkan NIM lain."

        if not error:
            Mahasiswa.objects.create(nim=nim, nama=nama, programstudi=programstudi, angkatan=angkatan)
            return redirect('daftar_mahasiswa')

    return render(request, 'mahasiswa/tambah.html', {'error': error})


def edit_mahasiswa(request, id):
    mhs = Mahasiswa.objects.get(id=id)
    error = ''
    if request.method == 'POST':
        nim = request.POST.get('nim', '').strip()
        nama = request.POST.get('nama', '').strip()
        programstudi = request.POST.get('programstudi', '').strip()
        angkatan = request.POST.get('angkatan', '').strip()

        # Validasi field wajib
        if not nim or not nama or not programstudi or not angkatan:
            error = "Semua field wajib diisi!"
        # Validasi NIM unik selain dirinya sendiri
        elif Mahasiswa.objects.filter(nim=nim).exclude(id=id).exists():
            error = "NIM sudah digunakan, masukkan NIM lain."

        if not error:
            mhs.nim = nim
            mhs.nama = nama
            mhs.programstudi = programstudi
            mhs.angkatan = angkatan
            mhs.save()
            return redirect('daftar_mahasiswa')

    return render(request, 'mahasiswa/edit.html', {'mhs': mhs, 'error': error})


def hapus_mahasiswa(request, id):
    mhs = Mahasiswa.objects.get(id=id)
    mhs.delete()
    return redirect('daftar_mahasiswa')
