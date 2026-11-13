"""編集不要：python check_logic.py 3 4 のように課題番号を指定できます。"""
import copy
from collections import Counter
import sys
import logic


def board():
    return {"cards": [1, 2, 1, 2], "face_up": [False] * 4,
            "matched": [False] * 4, "selected": [], "attempts": 0}


def opened(indices):
    game = board()
    game["selected"] = indices[:]
    for index in indices:
        game["face_up"][index] = True
    game["attempts"] = 1 if len(indices) == 2 else 0
    return game


def check1():
    for count in (1, 3, 8):
        cards = logic.create_cards(count)
        assert isinstance(cards, list), "数字のリストを返してください"
        assert Counter(cards) == Counter({i: 2 for i in range(1, count + 1)}), "各数字を2枚ずつ用意します"


def check2():
    for count in (1, 3, 8):
        game = logic.create_game(count)
        assert isinstance(game, dict), "辞書を返してください"
        assert Counter(game["cards"]) == Counter({i: 2 for i in range(1, count + 1)})
        assert game["face_up"] == [False] * (2 * count)
        assert game["matched"] == [False] * (2 * count)
        assert game["face_up"] is not game["matched"], "2つのリストを別々に作ってください"
        assert game["selected"] == [] and game["attempts"] == 0
    first, second = logic.create_game(2), logic.create_game(2)
    first["face_up"][0] = True
    assert second["face_up"] == [False] * 4, "新しいゲームの状態を共有しないでください"


def check3():
    game = board()
    before = copy.deepcopy(game)
    assert logic.can_flip(game, -1) is False
    assert logic.can_flip(game, 4) is False
    assert logic.can_flip(game, 0) is True
    assert game == before, "判定だけで状態を変えてはいけません"
    game = opened([0])
    assert logic.can_flip(game, 0) is False
    assert logic.can_flip(game, 1) is True
    game = opened([0, 1])
    assert logic.can_flip(game, 2) is False, "3枚目は選べません"
    game = board()
    game["matched"][0] = True
    assert logic.can_flip(game, 0) is False


def check4():
    game = board()
    before = copy.deepcopy(game)
    assert logic.flip_card(game, -1) is False
    assert game == before
    assert logic.flip_card(game, 0) is True
    assert game["selected"] == [0] and game["face_up"] == [True, False, False, False]
    assert game["attempts"] == 0
    before = copy.deepcopy(game)
    assert logic.flip_card(game, 0) is False
    assert game == before, "同じカードを再び押しても変化しません"
    assert logic.flip_card(game, 1) is True
    assert game["attempts"] == 1 and game["selected"] == [0, 1]
    before = copy.deepcopy(game)
    assert logic.flip_card(game, 2) is False
    assert game == before


def check5():
    for indices, expected in (([], False), ([0], False), ([0, 1], False), ([0, 2], True)):
        game = opened(indices)
        before = copy.deepcopy(game)
        assert logic.is_match(game) is expected, f"選択位置{indices}の判定を確認"
        assert game == before


def check6():
    for indices in ([], [0]):
        game = opened(indices)
        before = copy.deepcopy(game)
        assert logic.resolve_turn(game) == "waiting"
        assert game == before
    game = opened([0, 1])
    before = copy.deepcopy(game)
    assert logic.resolve_turn(game) == "mismatch"
    assert game == before, "不一致では、待ち時間が終わるまで状態を残します"
    game = opened([0, 2])
    assert logic.resolve_turn(game) == "match"
    assert game["matched"] == [True, False, True, False]
    assert game["face_up"] == [True, False, True, False]
    assert game["selected"] == [] and game["attempts"] == 1


def check7():
    game = {"cards": [1, 1, 2, 3, 2, 3], "face_up": [True, True, True, True, False, False],
            "matched": [True, True, False, False, False, False], "selected": [2, 3], "attempts": 4}
    assert logic.hide_unmatched(game) is None
    assert game["face_up"] == [True, True, False, False, False, False]
    assert game["selected"] == [] and game["attempts"] == 4
    assert game["matched"] == [True, True, False, False, False, False]
    for indices in ([], [0], [0, 2]):
        game = opened(indices)
        before = copy.deepcopy(game)
        logic.hide_unmatched(game)
        assert game == before, "2枚未満や一致の場合は変更しません"


def check8():
    game = board()
    assert logic.is_cleared(game) is False
    game["face_up"] = [True] * 4
    assert logic.is_cleared(game) is False, "表向きと成立済みは別です"
    game["matched"] = [True, False, True, False]
    assert logic.is_cleared(game) is False
    game["matched"] = [True] * 4
    before = copy.deepcopy(game)
    assert logic.is_cleared(game) is True
    assert game == before
    game = {"cards": [], "face_up": [], "matched": [], "selected": [], "attempts": 0}
    assert logic.is_cleared(game) is False


def main():
    checks = [check1, check2, check3, check4, check5, check6, check7, check8]
    try:
        numbers = [int(arg) for arg in sys.argv[1:]] or list(range(1, 9))
        if any(number < 1 or number > 8 for number in numbers):
            raise ValueError
    except ValueError:
        print("課題番号は1〜8です。例：python check_logic.py 1 2")
        return 2
    failed = 0
    for number in numbers:
        try:
            checks[number - 1]()
            print(f"課題{number}：OK")
        except Exception as error:
            failed += 1
            print(f"課題{number}：未完成または要確認 — {type(error).__name__}: {error}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
