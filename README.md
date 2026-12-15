# PDFかんたん記入

PDFの書類に文字・チェック・〇・印鑑などを、枠に合わせて自動で配置して書き込めるブラウザツールです。

- 使う：https://furutamaikaa-cloud.github.io/pdf-kinyu/
- PDFの処理はすべて閲覧者のブラウザの中で行われ、サーバーには送信されません（index.html の Content-Security-Policy で外部への送信を禁止しています）。
- 同梱ライブラリ：pdf.js 3.11.174（Apache-2.0）、pdf-lib 1.17.1（MIT）。ライセンスは lib/ にあります。

## 更新のしかた
`tools/source.html` を編集し、`python3 tools/build_deploy.py <node_modules>` で index.html と lib/ を作り直します。
