# -*- coding: utf-8 -*-
"""《植物大世界》1000 种推进 · 名称唯一性检查
用法：python3 atlas_name_check.py 候选名1 候选名2 ...
     或 python3 atlas_name_check.py --file candidates.txt（每行一个中文名）
输出：与在册名录冲突的名字、可用名字、现有在册数。
在册名录来源：atlas_data.json（340 种基准）；新辑立项后由 build 流程追加。
"""
import json,sys,os
DATA='/data/workspace/atlas_data.json'
def names():
    r=json.load(open(DATA,encoding='utf-8'))
    return set(x['name'] for x in r), len(r)
def main():
    cur,total=names()
    args=sys.argv[1:]
    if args and args[0]=='--file':
        args=[x.strip() for x in open(args[1],encoding='utf-8') if x.strip()]
    if not args:
        print('在册名录：%d 种；请传入候选中文名'%total); return
    hit=[x for x in args if x in cur]
    ok=[x for x in args if x not in cur]
    print('在册 %d 种｜候选 %d 个｜冲突 %d｜可用 %d'%(total,len(args),len(hit),len(ok)))
    if hit: print('冲突（须换名或明确作为对照，不新增）：','、'.join(hit))
    if ok: print('可用：','、'.join(ok))
    print('注意：每辑须凑足 10 个可用名；同一学名不同中文俗名也须人工核对，避免同物异名重复收录。')
if __name__=='__main__': main()
