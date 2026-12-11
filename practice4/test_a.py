"""問題A「最長の連続記録」：同じフォルダーに a.py を置き、python test_a.py で採点。"""
from pathlib import Path
import subprocess
import sys

ANSWER_FILE = Path(__file__).resolve().with_name("a.py")

# （毎日の勉強時間、期待する最長日数、確認する条件）
CASES = [
    ([29], 0, "29分は30分以上に含まれません。"),
    ([30], 1, "ちょうど30分の日も1日として数えます。"),
    ([31, 45, 60], 3, "30分以上の日が続いたら、連続日数を増やします。"),
    ([0, 15, 29], 0, "条件を満たす日がなければ答えは0です。"),
    ([40, 29, 40], 1, "29分の日で記録が途切れます。前後の日数はつなげません。"),
    ([40, 40, 40, 0, 30], 3, "連続記録が途切れても、それまでの最長記録は残します。"),
    ([30, 0, 40, 50, 60], 3, "最終日まで続く記録も最長記録に含めます。"),
    ([30, 30, 0, 45, 45], 2, "同じ長さの記録が2回あっても、足し合わせません。"),
]


def check(minutes, expected, rule):
    lines = [str(len(minutes))] + [str(value) for value in minutes]
    context = f"確認する条件：{rule}\n各日の勉強時間：{minutes}"
    try:
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(ANSWER_FILE)],
            input="\n".join(lines) + "\n",
            capture_output=True, encoding="utf-8", errors="replace", timeout=3,
        )
    except subprocess.TimeoutExpired:
        raise AssertionError(f"{context}\n3秒以内に終了しませんでした。") from None

    assert result.returncode == 0, f"{context}\n実行エラー：\n{result.stderr.strip()}"
    actual = result.stdout.strip()
    assert actual, f"{context}\n何も出力されていません。最後に答えをprintしてください。"
    assert actual == str(expected), (
        f"{context}\n期待する出力：{expected}\n実際の出力：{actual!r}"
        "\n最長の連続日数を整数1つで出力してください。"
    )


def main():
    if not __debug__:
        sys.exit("アサートを使うため、-Oを付けずに実行してください。")
    if not ANSWER_FILE.is_file():
        sys.exit(f"a.py が見つかりません。テストと同じフォルダーに置いてください。\n{ANSWER_FILE}")
    passed = 0
    for number, (minutes, expected, rule) in enumerate(CASES, start=1):
        try:
            check(minutes, expected, rule)
        except AssertionError as error:
            print(f"テスト{number}：不合格\n{error}\n")
        else:
            passed += 1
            print(f"テスト{number}：合格")
    print(f"結果：{len(CASES)}件中 {passed}件合格")
    return 0 if passed == len(CASES) else 1


if __name__ == "__main__":
    raise SystemExit(main())
