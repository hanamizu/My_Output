import fitz

# === ここを設定してください ===
INPUT_FILE = "keireki.pdf"        # アップロードしたファイル名
OUTPUT_FILE = "masked_output.pdf"  # 完成後のファイル名

# ❌ 消したい単語をカンマ区切りでいくつでも追加できます
TARGET_WORDS = ["メールアドレス", "電話番号"] 
# ============================

doc = fitz.open(INPUT_FILE)

for page in doc:
    # 登録した消したい単語をひとつずつループ処理
    for target in TARGET_WORDS:
        quads = page.search_for(target)
        if quads:
            for quad in quads:
                # 文字列の場所に黒塗りの墨消しを設定 (fill=(0,0,0)で黒塗り)
                page.add_redact_annot(quad, fill=(0, 0, 0))
                
    # ページ内のすべての墨消しを一括で物理削除
    page.apply_redactions() 

doc.save(OUTPUT_FILE)
doc.close()
print("すべての対象単語のマスキングが完了しました！")
