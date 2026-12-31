"""Copy skills to a personal Codex directory. Never replace an existing skill."""
from pathlib import Path
import argparse,os,shutil

root=Path(__file__).resolve().parents[1]
cli=argparse.ArgumentParser()
cli.add_argument('--home',type=Path,default=Path(os.environ.get('CODEX_HOME') or Path.home()/'.codex'))
cli.add_argument('--only',choices=['slide-craft','script-craft'])
args=cli.parse_args()
names=[args.only] if args.only else ['slide-craft','script-craft']
dest=args.home.expanduser().resolve()/'skills'
for name in names:
    if (dest/name).exists() or (dest/name).is_symlink():
        cli.error(f'Already installed: {dest/name}. Back up and review your local changes before replacing.')
for name in names:
    shutil.copytree(root/'skills'/name,dest/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    print('Installed',dest/name)
