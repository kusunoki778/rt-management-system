import sqlite3, sys, os

SQLITE = 'database/database.sqlite'
OUTPUT = 'database/mysql_data.sql'

# Tables to export, in FK-friendly order
TABLES = [
    'users',
    'warga',
    'kategori_pemasukan',
    'pemasukan',
    'kategori_pengeluaran',
    'pengeluaran',
    'pengumuman',
    'aktivitas',
    'pembayaran_bulanan',
    'surat_pengantar',
    'laporan_warga',
]

def sql_val(value):
    if value is None:
        return 'NULL'
    if isinstance(value, (int, float)):
        return str(value)
    # escape single quote/backslash for MySQL
    s = str(value)
    s = s.replace('\\', '\\\\').replace("'", "\\'")
    return "'" + s + "'"

def main():
    conn = sqlite3.connect(SQLITE)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    lines = []
    lines.append('-- MySQL data export from SQLite')
    lines.append('SET FOREIGN_KEY_CHECKS=0;')
    lines.append('')

    for table in TABLES:
        cur.execute(f"SELECT * FROM `{table}`")
        rows = cur.fetchall()
        if not rows:
            continue
        cols = [d[0] for d in cur.description]
        lines.append(f'-- data for table `{table}`')
        for row in rows:
            vals = ','.join(sql_val(row[c]) for c in cols)
            col_list = ','.join(f'`{c}`' for c in cols)
            lines.append(f"INSERT INTO `{table}` ({col_list}) VALUES ({vals});")
        lines.append('')

    lines.append('SET FOREIGN_KEY_CHECKS=1;')
    with open(OUTPUT, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    print(f'Wrote {OUTPUT}')

if __name__ == '__main__':
    main()
