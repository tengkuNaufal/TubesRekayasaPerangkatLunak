import webbrowser
import os
from src.model.PromoModel import PromoRepository  # [BARU] Import Promo Repo

def generateStrukHtml(transaction, product_repo, member_name):
    """
    transaction: object Transaction
    product_repo: instance ProductRepository
    """
    promo_repo = PromoRepository() # [BARU] Init Repo
    
    # [BARU] Ambil promo jika ada di transaksi
    active_promo = None
    if transaction.promoID:
        active_promo = promo_repo.getPromoByID(transaction.promoID)

    items = {}

    # 1. Grouping Item berdasarkan ID
    for pid in transaction.listProduct:
        if pid not in items:
            product = product_repo.getProductByID(pid)
            items[pid] = {
                "id": pid, # Simpan ID untuk cek promo
                "name": product.name,
                "price": product.price, # Harga dasar
                "qty": 1
            }
        else:
            items[pid]["qty"] += 1

    # 2. Generate Baris HTML dengan Logika Promo
    rows = ""
    subtotal = 0
    
    for item in items.values():
        pid = item["id"]
        base_price = item["price"]
        qty = item["qty"]
        
        # Default: Harga Normal
        final_line_total = base_price * qty
        note = ""

        # [BARU] Cek Promo
        if active_promo and active_promo.isValid():
            
            # KASUS 1: DISCOUNT (Potong Harga Satuan)
            if active_promo.promoType == "DISCOUNT" and active_promo.targetProductID == pid:
                discounted_price = active_promo.applyPromo(base_price)
                final_line_total = discounted_price * qty
                note = f"<br><small>(Disc {active_promo.discountValue:.0f}%)</small>"
            
            # KASUS 2: BUY X GET Y (Potong Qty Bayar)
            elif active_promo.promoType == "buyXGetY" and active_promo.buyProductID == pid:
                # Hitung barang gratis
                paid_qty = item["qty"]
                free_qty = active_promo.applyPromo(paid_qty) 
                final_line_total = base_price * paid_qty
                
                if free_qty > 0:
                    #note = f"<br><small>(Free {free_qty} item)</small>"
                    note = f"<br><small><i>** {active_promo.name} **</i> (Free {free_qty} item)</small>"

        subtotal += final_line_total
        
        # Format Rupiah sederhana
        rows += f"""
        <tr>
            <td>{item['name']}{note}</td>
            <td>{item['qty']}</td>
            <td>{item['price']:,.0f}</td>
            <td>{final_line_total:,.0f}</td>
        </tr>
        """

    # Format HTML
    html_content = f"""
    <html>
    <head>
        <title>Struk Transaksi #{transaction.transactionID}</title>
        <style>
            body {{ font-family: 'Courier New', monospace; width: 300px; margin: 0 auto; }}
            h2, p {{ margin: 5px 0; }}
            table {{ width: 100%; border-collapse: collapse; margin-top: 10px; }}
            td, th {{ padding: 5px 2px; text-align: left; font-size: 12px; vertical-align: top; }}
            th {{ border-bottom: 1px dashed #000; }}
            tfoot td {{ border-top: 1px dashed #000; font-weight: bold; padding-top: 10px; }}
            .text-right {{ text-align: right; }}
        </style>
        <script>
            window.onload = function() {{
                window.print();
            }};
        </script>
    </head>
    <body>
        <center>
            <h2>CAFE NAUFAL</h2>
            <p>Jl. Tubagus Ismail No. 69</p>
        </center>
        <br>
        <p>ID Trx  : #{transaction.transactionID}</p>
        <p>Member  : {member_name if member_name else '-'}</p>
        <p>Tanggal : {transaction.date.strftime('%d-%m-%Y %H:%M')}</p>
        <table>
            <thead>
                <tr>
                    <th width="40%">Item</th>
                    <th width="15%">Qty</th>
                    <th width="20%">Harga</th>
                    <th width="25%" class="text-right">Total</th>
                </tr>
            </thead>
            <tbody>
                {rows}
            </tbody>
            <tfoot>
                <tr>
                    <td colspan="3">Total Bayar</td>
                    <td class="text-right">Rp {subtotal:,.0f}</td>
                </tr>
            </tfoot>
        </table>
        <br>
        <p>Metode: {transaction.paymentMethod}</p>
        <center>
            <p>*** Terima Kasih ***</p>
        </center>
    </body>
    </html>
    """
    return html_content

def printTransaction(transaction, product_repo, member_name):
    html = generateStrukHtml(transaction, product_repo, member_name)
    # Simpan di folder temp atau current
    filename = f"struk_{transaction.transactionID}.html"
    abs_path = os.path.abspath(filename)
    
    with open(abs_path, "w", encoding="utf-8") as f:
        f.write(html)
    
    webbrowser.open('file://' + abs_path)