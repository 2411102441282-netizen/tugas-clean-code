MAX_TOPUP = 50000
ADMIN_FEE_RATE = 0.1

def hitung_total_topup(jumlah_item, harga_per_item, biaya_tambahan):
    total = jumlah_item * harga_per_item
    total += biaya_tambahan

    if total > MAX_TOPUP:
        total = MAX_TOPUP

    biaya_admin = total * ADMIN_FEE_RATE

    return total, biaya_admin