import webbrowser
import os

def generate_struk_html(transaction, product_repo, member_name=""):
    """
    transaction: object Transaction
    product_repo: instance ProductRepository untuk lookup nama/harga
    """
    items = {}

    # Hitung jumlah tiap product
    for pid in transaction.listProduct:
        if pid not in items:
            product = product_repo.getProductByID(pid)
            items[pid] = {
                "name": product.name,
                "price": product.price,
                "qty": 1
            }
        else:
            items[pid]["qty"] += 1

    # Generate baris HTML
    rows = ""
    subtotal = 0
    for item in items.values():
        total_item = item["price"] * item["qty"]
        subtotal += total_item
        rows += f"<tr><td>{item['name']}</td><td>{item['qty']}</td><td>{item['price']}</td><td>{total_item}</td></tr>"

    # Format HTML
    html_content = f"""
    <html>
    <head>
        <title>Struk Transaksi #{transaction.transactionID}</title>
        <style>
            body {{ font-family: monospace; width: 280px; }}
            table {{ width: 100%; border-collapse: collapse; }}
            td, th {{ padding: 4px; text-align: left; }}
            th {{ border-bottom: 1px solid #000; }}
            tfoot td {{ border-top: 1px solid #000; font-weight: bold; }}
        </style>
        <script>
            window.onload = function() {{
                window.print();  // otomatis memunculkan dialog print
            }};
        </script>
    </head>
    <body>
        <h2 style="text-align:center;">CAFE NAUFAL</h2>
        <p>Member: {member_name if member_name else '-'}</p>
        <p>Tanggal: {transaction.date.strftime('%d-%m-%Y %H:%M:%S')}</p>
        <table>
            <tr><th>Item</th><th>Qty</th><th>Harga</th><th>Total</th></tr>
            {rows}
            <tfoot>
                <tr><td colspan="3">Subtotal</td><td>{subtotal}</td></tr>
                <tr><td colspan="3">Total</td><td>{transaction.totalPayment}</td></tr>
            </tfoot>
        </table>
        <p>Payment Method: {transaction.paymentMethod}</p>
        <p>Terima kasih atas kunjungan Anda!</p>
    </body>
    </html>
    """
    return html_content

def print_transaction(transaction, product_repo, member_name=""):
    html = generate_struk_html(transaction, product_repo, member_name)
    filename = f"struk_{transaction.transactionID}.html"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(html)
    # buka di browser → print dialog otomatis
    webbrowser.open('file://' + os.path.realpath(filename))
