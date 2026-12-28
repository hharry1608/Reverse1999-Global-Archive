"""Import exactly one public Global 3.9.0 collection from the original release.
Uses temporary storage on the GitHub runner. Existing assets are checked, never replaced.
"""
import csv, hashlib, html, io, json, os, re, subprocess, tempfile, zipfile
from collections import defaultdict
from pathlib import Path, PurePosixPath as P

ROOT = 'hharry1608/Reverse1999-Global-'
WEB = 'https://github.com/' + ROOT
HUB = WEB + 'Archive'
PLAYER = 'https://hharry1608.github.io/Reverse1999-Global-Archive/'
RAW = 'https://raw.githubusercontent.com/' + ROOT + 'Archive/ecb9a8282f5a340358fa5afac46fecdf47750353/'
ZIP = HUB + '/releases/download/v3.9.0/'
CHECKS = {
    'manifest.tsv': '6edd9e522b1e246bc5a6da52b6918d70c6f7906482034f2266753f9ea840a450',
    'NOTICE.txt': '3653ce2d4899d6fc70d2df995faed1bd2f2879ca2c96df306287c1b97d75ece2',
    'volumes.json': 'f68be24722245e5e33eb1dc073d1fb6b485e46856a70f7985b4f5baba320c798'
}
GROUPS = {'Image':['Image'], 'Voice':['Decoded','Origin'], 'Story':['Text'], 'Live2D':['Live2D']}
LABELS = {'Image':'图片', 'Voice':'英语语音', 'Story':'五语剧情', 'Live2D':'角色模型'}
KEY = os.environ['GITHUB_REPOSITORY'].split('-')[-1]
REPO = WEB + KEY


def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def get(url, path, digest):
    subprocess.run(['curl','-fsSL','--proto','=https','--retry','5','--retry-all-errors',
                    '--connect-timeout','25','--max-time','1200','-o',str(path),url], check=True)
    with path.open('rb') as f:
        require(hashlib.file_digest(f, 'sha256').hexdigest()==digest, 'Hash mismatch: '+path.name)
    return path


def dest(src):
    n = P(src)
    if src.startswith('Decoded/'):
        bank = n.stem.rsplit('_',1)[0]
        group = 'Plot' if bank.startswith('plotvoc') else 'Activity' if bank.startswith('activityvoc') else 'Character'
        return f'Decoded/en/{group}/{bank}/{n.name}'
    if src.startswith(('Text/groups/','Text/steps/')):
        return f"{n.parent}/{n.stem.split('_')[-1][:2]}/{n.name}"
    return src


def guides(entries, vols, notice):
    home = f'[总目录]({HUB}) · [检索与预览]({PLAYER}#{KEY}) · [整包下载]({HUB}/releases/tag/v3.9.0)'
    result = {'NOTICE.txt':notice, '.gitattributes':'*.json -text\n*.mp3 binary\n*.bnk binary\n*.png binary\n*.moc3 binary\n'}
    header = [f'# 重返未来：1999 · {LABELS[KEY]} / {KEY}',home,
              f'国际服 Windows 版 **3.9.0** · {len(entries):,} 个素材文件 · 原作及素材 © 深蓝互动 Bluepoch Co., Ltd.']
    contents = []
    def readme(folder,title,body):
        result[folder+'/README.md'] = f'# {title}\n\n{home}\n\n' + body + '\n\n© Bluepoch Co., Ltd. · 非官方整理\n'
    if KEY == 'Voice':
        header += ['[浏览 MP3](Decoded/en) · [原始 BNK](Origin/en) · [打开播放器]('+PLAYER+'#Voice)',
                   '在播放器中输入角色编号、NPC 编号或章节名，即可逐条试听、切换片段和下载。每个音频目录均链接到对应的 BNK。编号沿用客户端文件名，尚未与剧情对白逐句匹配。',
                   'Search by filename or ID in the player. Each folder groups the MP3s from one source bank. The optional speech packs were absent from this installation.']
        banks = defaultdict(list)
        for dst, size, note, part in entries:
            if dst.endswith('.mp3'):
                banks[P(dst).parent].append((int(P(dst).stem.rsplit('_',1)[-1] or '1'),dst))
        origins = {P(e[0]).stem for e in entries if e[0].endswith('.bnk')}
        require({p.name for p in banks}==origins and len(origins)==590,'Bank coverage')
        for section,caption in [('Character','角色'),('Activity','活动'),('Plot','剧情')]:
            subset = sorted(p for p in banks if p.parent.name==section)
            path = 'Decoded/en/'+section
            contents.append(f'- [{caption} · {section}]({path}) · {len(subset)} 个语音包，{sum(len(banks[p]) for p in subset):,} 条录音')
            table = ['|语音包|条数|原始文件|','|---|---:|---|']
            for p in subset:
                bank = p.name
                raw = f'{REPO}/blob/main/Origin/en/{bank}.bnk'
                table.append(f'|[{bank}]({bank})|{len(banks[p])}|[BNK]({raw})|')
                lines = [f'[原始 BNK]({raw}) · [本组试听]({PLAYER}#Voice/{bank})\n',
                       '|序号|试听|文件|','|---:|---|---|']
                for n,dst in sorted(banks[p]):
                    lines.append(f'|{n}|[播放]({PLAYER}#file/{dst})|[{P(dst).name}]({P(dst).name})|')
                readme(str(p),bank,'\n'.join(lines))
            readme(path,caption+' · '+section,'\n'.join(table))
        readme('Decoded/en','英语语音 · MP3','\n'.join(s.replace('](Decoded/en/','](') for s in contents))
    if KEY == 'Story':
        header += ['按剧情 ID 的前两位分目录。打开下方索引可按标题查找同一段剧情的分组和步骤。步骤包含简中、繁中、英语、韩语及日语字段，部分条目缺译。页面含剧透。',
                   '[分组 / Groups](Text/groups) · [步骤 / Steps](Text/steps) · [场景索引 / Backgrounds](Text/json_zone_storybg.json)']
        byid = defaultdict(list)
        paths = {e[0] for e in entries}
        for dst,size,note,part in entries:
            if '/steps/' in dst:
                g = dst.replace('/steps/','/groups/').replace('_step_','_group_')
                require(g in paths,'Missing group')
                sid = P(dst).stem.split('_')[-1]
                label = html.escape(' '.join(str(note).split())).replace('|','&#124;').replace('[','&#91;').replace(']','&#93;').replace(chr(96),'&#96;')
                byid[sid[:2]].append(f'|{sid}|{label}|[阅读]({PLAYER}#file/{dst})|[Steps](../{dst}) · [Groups](../{g})|')
        for part,lines in sorted(byid.items()):
            contents.append(f'- [编号 {part}…](Index/{part}.md) · {len(lines)} 组')
            result[f'Index/{part}.md']=f'# 剧情 ID · {part}…\n\n{home}\n\n|ID|标题|对白|JSON|\n|---|---|---|---|\n'+'\n'.join(lines)+'\n'
    if KEY == 'Live2D':
        header += ['[模型目录](Live2D) · **284** 个 MOC3 和 **916** 张贴图。请保留同一目录下的全部文件。编号、皮肤后缀及版本前缀沿用原始名称。',
                   'These are model components. Standalone model3.json, motions, expressions and physics are unavailable. 这里可以预览贴图，无法直接播放完整动画。']
        body = ['|模型目录|MOC3|贴图|','|---|---|---:|']
        for dst,*_ in entries:
            if dst.endswith('.moc3'):
                folder = P(dst).parent.name
                pngs = [e[0] for e in entries if P(e[0]).parent==P(dst).parent and e[0].endswith('.png')]
                require(pngs,'Missing model texture')
                body.append(f'|[{folder}]({folder})|[{P(dst).name}]({folder}/{P(dst).name})|[查看 {len(pngs)} 张]({PLAYER}#Live2D/{folder})|')
        readme('Live2D','模型与贴图','\n'.join(body))
        contents.append('[按目录查找对应的模型与贴图](Live2D#readme)')
    if KEY == 'Image':
        header += ['选择分类进入 GitHub 文件夹，点击 PNG 查看原图。网页目录可按版本号或文件名检索，按需加载图片。剧情图片含剧透。','Open any PNG on GitHub to preview it. Use **Download raw file** for the original lossless export.']
        for folder,desc in [('storybg/story_atcg','剧情 CG'),('storybg/story_bg','场景背景'),('headicon','头像'),('signature','签名'),('handbook_equip','心相图鉴'),('equipment_suit','心相套装'),('seasoncelebritycard','赛季卡牌'),('sundry','加载图等')]:
            n = sum(e[0].startswith('Image/'+folder+'/') for e in entries)
            if n:contents.append(f'- [{desc}](Image/{folder}) · {n:,} · [预览]({PLAYER}#Image/{folder})')
    packs = ' · '.join('[{} {:03d}]({}{})'.format(v['category'],int(v['filename'][-7:-4]),ZIP,v['filename']) for v in vols)
    result['README.md']='\n\n'.join(header+['## 分类浏览','\n'.join(contents),'## ZIP 分卷',packs,
        '点击 GitHub 文件页的 **Download raw file** 可保存单个文件。分库沿用原始文件名，语音和剧情新增分级目录。文件校验值和原始压缩包路径见[总清单]('+HUB+'/blob/main/manifest.tsv)。',
        '## 版权与来源',notice.strip(),'目录参考 [Yu-Misaka/Reverse1999-OST](https://github.com/Yu-Misaka/Reverse1999-OST)。素材来自国际服本地客户端。'])+'\n'
    result['catalog.json'] = json.dumps(entries,ensure_ascii=False,separators=(',',':'))+'\n'
    return {p:v.encode() for p,v in result.items()}


def oid(data):
    return hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()


def build(tmp):
    require(KEY in GROUPS and os.environ['GITHUB_REPOSITORY']==ROOT+KEY and os.environ['GITHUB_REF']=='refs/heads/main','Wrong destination')
    meta = {n:get(RAW+n,tmp/n,h).read_text(encoding='utf8') for n,h in CHECKS.items()}
    files = list(csv.DictReader(io.StringIO(meta['manifest.tsv']),delimiter='\t'))
    volumes = json.loads(meta['volumes.json'])['volumes']
    require(len(files)==20554 and len(volumes)==14,'Invalid inventory')
    vols = [v for v in volumes if v['category'] in GROUPS[KEY]]
    db = tmp/'mirror.git'
    db.mkdir()
    def git(*args,stdin=None):
        return subprocess.run(['git','-c','credential.helper=!gh auth git-credential',
             '-c','user.name=github-actions[bot]','-c','user.email=41898282+github-actions[bot]@users.noreply.github.com',
             '-c','core.autocrlf=false','-c','gc.auto=0','-c','pack.window=0',
             '-c','pack.threads=2','-c','core.compression=1',*args],
             input=stdin,cwd=db,stdout=subprocess.PIPE,check=True).stdout.decode().strip()
    git('init','--bare','-q','-b','main')
    git('remote','add','origin',REPO+'.git')
    git('fetch','-q','--no-tags','--depth=1','--filter=blob:none','origin','refs/heads/main')
    git('update-ref','refs/heads/main',git('rev-parse','FETCH_HEAD'))
    def tree():
        return {line.split('\t',1)[1]:line.split()[2] for line in git('ls-tree','-r','HEAD').splitlines()}
    git('read-tree','HEAD')
    old = tree()
    expected = {}
    def commit(stage, title):
        nonlocal old
        if not stage: return
        with tempfile.TemporaryDirectory(dir=tmp) as d:
            paths = []
            for i,(p,source) in enumerate(stage.items()):
                if isinstance(source,bytes):
                    sourcefile = Path(d)/str(i)
                    sourcefile.write_bytes(source)
                else:
                    sourcefile = source
                paths.append(sourcefile.resolve().as_posix())
            hashed = git('hash-object','--no-filters','-w','--stdin-paths',stdin=('\n'.join(paths)+'\n').encode()).splitlines()
        require(len(hashed)==len(stage),'Missing objects')
        lines = []
        for p,h in zip(stage,hashed):
            require(h==expected[p],f'Git blob mismatch: {p}')
            lines.append(f'100644 {h}\t{p}\n')
        git('update-index','--index-info',stdin=''.join(lines).encode())
        new = git('commit-tree',git('write-tree'),'-p','HEAD','-m',title)
        git('update-ref','refs/heads/main',new)
        git('push','--quiet','origin','refs/heads/main:refs/heads/main')
        old = tree()
        require(all(old.get(p)==expected[p] for p in stage),'Tree mismatch')
        print(f'{title} · {len(stage)} paths · {new}',flush=True)
    def register(path,data):
        require(path not in expected,'Duplicate destination')
        expected[path] = oid(data)
        if path in old:
            require(old[path]==expected[path],f'Existing file differs: {path}')
            return False
        return True
    notice = meta['NOTICE.txt']
    entries = []
    initial = {'NOTICE.txt':notice.encode()} if register('NOTICE.txt',notice.encode()) else {}
    for v in vols:
        name = v['filename']
        part = [r for r in files if r['volume']==name]
        require(len(part)==v['files'],'Unexpected volume membership')
        print('Checking',name,flush=True)
        with tempfile.TemporaryDirectory(dir=tmp) as td:
            temp = Path(td)
            z = get(ZIP+name,temp/name,v['sha256'])
            with zipfile.ZipFile(z) as archive:
                require(len(archive.namelist())==len(set(archive.namelist())),'Duplicate ZIP member')
                stage = dict(initial)
                for i,r in enumerate(part):
                    src = r['path']
                    dst = dest(src)
                    size = int(r['bytes'])
                    require(re.fullmatch(r'[A-Za-z0-9_./-]+',dst) and '..' not in dst and dst.split('/')[0]==v['category'],'Path mismatch')
                    require(archive.getinfo(src).file_size==size and 0<size<100000000,src)
                    data = archive.read(src)
                    require(hashlib.sha256(data).hexdigest()==r['sha256'],src)
                    title = json.loads(data)[0] if '/steps/' in src else ''
                    entries.append([dst,size,title,name])
                    if register(dst,data):
                        path = temp/str(i)
                        path.write_bytes(data)
                        stage[dst] = path
            commit(stage,'Import verified '+name.removesuffix('.zip')+' · © Bluepoch Co., Ltd.')
            initial.clear()
    require(len(entries)==sum(r['path'].split('/')[0] in GROUPS[KEY] for r in files),'Wrong asset count')
    docs = guides(entries,vols,notice)
    commit({p:b for p,b in docs.items() if p!='NOTICE.txt' and register(p,b)},'Index '+KEY+' assets and link individual previews and original ZIPs')
    require(all(old.get(p)==h for p,h in expected.items()),'Incomplete mirror')
    tip = git('rev-parse','HEAD')
    require(git('ls-remote','origin','refs/heads/main').split()[0]==tip,'Remote main mismatch')
    summary = f'VERIFIED {KEY}: {len(entries):,} assets · {len(vols)} ZIPs · {len(docs)} supporting files · main {tip}'
    print(summary,flush=True)
    Path(os.environ['GITHUB_STEP_SUMMARY']).write_text(summary+'\n',encoding='utf8')


if __name__=='__main__':
    with tempfile.TemporaryDirectory() as t:
        build(Path(t))
