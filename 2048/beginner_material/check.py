
"""python check.py 7 --answers / python check.py 3"""
import argparse, importlib, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

def run(step, answers=False):
    source = "answers." if answers else ""
    passed=0
    for number in range(1,step+1):
        name=f"{source}step{number:02d}"
        module=importlib.import_module(name)
        try:
            if number == 1:
                assert module.load_example()==module.EXAMPLE
            elif number == 2:
                b=module.empty_board()
                assert module.add_random_tile(b)
                assert sum(v!=0 for r in b for v in r)==1
                assert all(v in (0,2,4) for r in b for v in r)
            elif number == 3:
                assert module.compress_left([0,2,0,4])==[2,4,0,0]
            elif number == 4:
                assert module.merge_left([2,2,2,2])==([4,4,0,0],8)
                assert module.merge_left([2,2,4,4])==([4,8,0,0],12)
            elif number == 5:
                b=[[2,0,2,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]]
                assert module.move_board(b,"right")[0][0]==[0,0,0,4]
                assert module.move_board(b,"left")[0][0]==[4,0,0,0]
            elif number == 6:
                b=[[2,4,8,16],[32,64,128,256],[512,1024,2,4],[8,16,32,64]]
                assert module.apply_move(b,"left")[2] is False
                assert module.apply_move(b,"left")[0]==b
            elif number == 7:
                assert module.is_won(module.WIN_EXAMPLE)
                assert module.is_game_over(module.LOSE_EXAMPLE)
                assert not module.is_game_over(module.empty_board())
            print(f"OK 基本確認 {number:02d}")
            passed+=1
        except AssertionError:
            print(f"NG 基本確認 {number:02d}")
    print(f"結果: {passed}/{step} 項目 OK")
    return passed==step

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("step",type=int,choices=range(1,8))
    parser.add_argument("--answers",action="store_true")
    args=parser.parse_args()
    sys.exit(0 if run(args.step,args.answers) else 1)
