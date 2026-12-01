# ucfsorter

u-center 2 の JSON 形式の設定ファイル（`.ucf`）の `items` 配列を、設定キー名のアルファベット順、次いで `layer` の数値順に並べ替えます。

## 使い方

リポジトリのディレクトリで [uv](https://docs.astral.sh/uv/) を使って実行します。

```sh
uv run sort_ucf.py CLAS_X20P.ucf
```

入力と同じディレクトリに `CLAS_X20P_sorted.ucf` を作成します。同名のファイルがある場合はエラーになります。

キー名は [pyubx2](https://github.com/semuconsulting/pyubx2) の設定データベースで引きます。機種の指定は不要です。D9 の `CFG-MSGOUT-UBX_RXM_QZSSL6_UART1` と `CFG-MSGOUT-UBX_RXM_QZSSL6_USB` は公式のインターフェース仕様に基づく補完があります。 [u-blox D9 QZS 1.01 Interface Description §3.9.3](https://content.u-blox.com/sites/default/files/u-blox-D9-QZS-1.01_InterfaceDescription_UBX-21031777.pdf#page=34)

名前を引けないキーは、ID ごとに一度だけ標準エラーに警告を出し、ファイルの `items` の末尾にキー ID の数値順、次いで `layer` の数値順で配置します。

u-center 2 は設定を一覧の上から順に送信します。ボーレートなど、適用順に依存する設定は送信前に順序を確認してください。 [u-center 2 User Guide §5.2.2](https://www.u-blox.com/en/info/u-center-2-user-guide)

## ライセンス

[BSD-3-Clause](LICENSE)
