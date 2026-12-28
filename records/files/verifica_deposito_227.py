"""Read-only deposit audit for Mathematical Materiality 2.27.

--archivi     : SHA-256 of the root files (SHA256SUMS.json), members of the ninth archive
                (INDICE_ARCHIVI_SHA256.json) and, if present in the same directory, the eight
                inherited archives (ARCHIVI_EREDITATI_2.25.json).
--descrittore : extract the eighth archive (inherited, 2.25) to a temporary copy and rerun
                verifica_descrittore_p11.py; SKIP if the archive is not in this directory.
--programma   : extract the ninth archive to a temporary copy and rerun verifica_programma.py
                (the 2.27 scaffolding A-K plus the test scripts of phases 2.26, 2.28, 2.29 and
                2.30; no external data); the verdict must match the deposited
                BILANCIO_CONTROLLI_20260908.json. Figures and outcome files are regenerated in
                the temporary copy; nothing is written into the deposit.
                `--orfanotrofio` is kept as a historical alias of this flag.
--replay      : the four 2.21 P2/P9 replays, if MM_validazione_P2_P9_2.20.zip is present.

Reproducing the 2.23 observational numbers (SPARC, condensate, cell) is done from the 2.23
version's own record (DOI 10.5281/zenodo.22615725), whose archive is inherited unchanged here
but not re-uploaded; that version's own verifica_deposito_223.py --collaudo remains the tool
for it."""
import argparse, hashlib, json, os, re, subprocess, sys, tempfile, zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent
NEW = 'MM_programma_post_225_2.27_20260908.zip'
EIGHTH = 'MM_esplorazione_descrittore_2.25_20260907.zip'
P12 = 'p12_programma_post_225'


def digest(p):
    with p.open('rb') as f: return hashlib.file_digest(f, 'sha256').hexdigest()


def safe(name):
    p = PurePosixPath(name)
    if p.is_absolute() or '..' in p.parts or ':' in name or '\\' in name: raise ValueError('Unsafe member ' + name)


def integrity(archives=False):
    hashes = json.loads((ROOT / 'SHA256SUMS.json').read_text(encoding='utf-8'))
    inherited = json.loads((ROOT / 'ARCHIVI_EREDITATI_2.25.json').read_text(encoding='utf-8'))['archives']
    names = {p.name for p in ROOT.iterdir() if p.is_file()}
    missing = set(hashes) - names
    extra = names - set(hashes) - {'MANIFEST.md', 'SHA256SUMS.json'} - set(inherited)
    errors = []; count = 0; checked_inherited = []
    for n, x in hashes.items():
        safe(n)
        if n not in missing and (digest(ROOT / n) != x['sha256'] or (ROOT / n).stat().st_size != x['bytes']): errors.append(n)
    for n, x in inherited.items():
        if (ROOT / n).exists():
            ok = digest(ROOT / n) == x['sha256'] and (ROOT / n).stat().st_size == x['bytes']
            checked_inherited.append(n)
            if not ok: errors.append(n + ':inherited')
    if archives:
        idx = json.loads((ROOT / 'INDICE_ARCHIVI_SHA256.json').read_text(encoding='utf-8'))
        for archive in sorted({x['archive'] for x in idx}):
            if not (ROOT / archive).exists(): continue
            expected = {x['path']: x for x in idx if x['archive'] == archive}
            with zipfile.ZipFile(ROOT / archive) as z:
                members = [i for i in z.infolist() if not i.is_dir()]
                actual = [i.filename for i in members]
                if len(actual) != len(set(x.casefold() for x in actual)) or set(actual) != set(expected): errors.append(archive + ':inventory')
                for i in members:
                    safe(i.filename)
                    with z.open(i) as f: h = hashlib.file_digest(f, 'sha256').hexdigest()
                    x = expected.get(i.filename, {})
                    if x.get('sha256') != h or x.get('bytes') != i.file_size: errors.append(archive + '!/' + i.filename)
                    count += 1
    result = dict(status='FAIL' if errors or missing or extra else 'PASS', visible_files=len(names),
                  archive_members_checked=count, inherited_archives_checked=checked_inherited,
                  inherited_archives_absent=sorted(set(inherited) - set(checked_inherited)),
                  missing=sorted(missing), extra=sorted(extra), errors=errors, read_only=True)
    print(json.dumps(result, indent=2)); return 0 if result['status'] == 'PASS' else 1


def run(cmd, cwd, env, timeout=180):
    r = subprocess.run([sys.executable, '-B', *cmd], cwd=cwd, env=env, text=True, encoding='utf-8', errors='replace',
                       capture_output=True, timeout=timeout)
    return r.returncode, r.stdout + r.stderr


def descrittore():
    if not (ROOT / EIGHTH).exists():
        print(json.dumps(dict(status='SKIP', reason=EIGHTH + ' non presente in questa cartella (ereditato nel record; scaricarlo accanto a questo script per il collaudo)')))
        return 0
    with tempfile.TemporaryDirectory(prefix='mm227_descrittore_') as tmp:
        root = Path(tmp)
        with zipfile.ZipFile(ROOT / EIGHTH) as z:
            for i in z.infolist(): safe(i.filename)
            z.extractall(root)
        before = {p.relative_to(root).as_posix(): digest(p) for p in root.rglob('*') if p.is_file()}
        env = os.environ.copy(); env.update(PYTHONDONTWRITEBYTECODE='1', PYTHONIOENCODING='utf-8')
        p11 = root / 'p11_geometria_descrittore'
        rc, out = run(['verifica_descrittore_p11.py'], p11, env)
        after = {p.relative_to(root).as_posix(): digest(p) for p in root.rglob('*') if p.is_file()}
        nuovi = sorted(set(after) - set(before)); cambiati = sorted(k for k in before if after.get(k) != before[k])
    try:
        interno = json.loads(out[out.index('{'):]); interno_status = interno.get('status')
    except Exception:
        interno = None; interno_status = None
    status = 'PASS' if rc == 0 and interno_status == 'PASS' and not cambiati else 'FAIL'
    result = dict(status=status, verificatore_interno=interno, codice_uscita=rc, sorgenti_modificati=cambiati,
                  file_nuovi_in_copia_temporanea=nuovi, read_only_deposit=True, copia_temporanea=True,
                  nota='Nessun dato osservativo; solo algebra e topologia (Fasi 1-6 ed epilogo, 2.25).')
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if status != 'PASS': print(out[-3000:], file=sys.stderr)
    return 0 if status == 'PASS' else 1


def programma():
    with tempfile.TemporaryDirectory(prefix='mm227_programma_') as tmp:
        root = Path(tmp)
        with zipfile.ZipFile(ROOT / NEW) as z:
            for i in z.infolist(): safe(i.filename)
            z.extractall(root)
        depositato = json.loads((root / P12 / 'BILANCIO_CONTROLLI_20260908.json').read_text(encoding='utf-8'))
        rigenerabili = lambda k: (k.endswith('.png')
                                  or re.search(r'ESITO_IMPALCATURA_2\.27_\d{8}(_[A-Z]+)?\.json$', k)
                                  or re.search(r'BILANCIO_CONTROLLI_\d{8}\.json$', k)
                                  or re.search(r'FASE_2\.\d\d/ESITO_[^/]+\.json$', k)
                                  or k.endswith('esegui_tutto_out.txt'))
        before = {p.relative_to(root).as_posix(): digest(p) for p in root.rglob('*') if p.is_file()}
        env = os.environ.copy(); env.update(PYTHONDONTWRITEBYTECODE='1', PYTHONIOENCODING='utf-8', MPLBACKEND='Agg')
        rc, out = run(['verifica_programma.py'], root / P12, env, timeout=7200)
        after = {p.relative_to(root).as_posix(): digest(p) for p in root.rglob('*') if p.is_file()}
        nuovi = sorted(set(after) - set(before))
        cambiati = sorted(k for k in before if after.get(k) != before[k] and not rigenerabili(k))
        figure_rigenerate = sorted(k for k in before if after.get(k) != before[k] and k.endswith('.png'))
        esiti = sorted(p for p in root.glob(P12 + '/BILANCIO_CONTROLLI_*.json'))
        nuovo = json.loads(esiti[-1].read_text(encoding='utf-8')) if esiti else {}
    m = re.search(r'(\d+)/(\d+) controlli superati — (PASS|FAIL)', out)
    riga = dict(n_pass=int(m.group(1)), n_totale=int(m.group(2)), verdetto=m.group(3)) if m else None
    coincide = bool(riga and riga['verdetto'] == 'PASS' and riga['n_pass'] == riga['n_totale']
                    == depositato.get('controlli_totali') == depositato.get('controlli_superati'))
    falliti = list(nuovo.get('errori') or [])
    status = 'PASS' if rc == 0 and coincide and not cambiati and not falliti else 'FAIL'
    result = dict(status=status, codice_uscita=rc, verdetto_rilanciato=riga,
                  verdetto_depositato=dict(n_pass=depositato.get('controlli_superati'), n_totale=depositato.get('controlli_totali'), verdetto=depositato.get('verdetto')),
                  controlli_falliti=falliti, sorgenti_modificati=cambiati, figure_rigenerate=figure_rigenerate,
                  file_nuovi_in_copia_temporanea=nuovi, read_only_deposit=True, copia_temporanea=True,
                  nota='Nessun dato esterno: Hodge, aggiornamento ritardato esatto, elicita, difetto, cella, reticolo 2+1, covarianza, massa nulla, reticolo 3+1.')
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if status != 'PASS': print(out[-4000:], file=sys.stderr)
    return 0 if status == 'PASS' else 1


def replay():
    cap = ROOT / 'MM_validazione_P2_P9_2.20.zip'
    if not cap.exists(): print(json.dumps(dict(status='SKIP', reason="MM_validazione_P2_P9_2.20.zip non presente (ereditato nel record)"))); return 0
    commands = [['verifica_integrita_p9.py'], ['audit_gauge_deltaF_p2.py', '--replay'],
                ['audit_finale_continuazione_profonda_p2.py', '--replay'], ['audit_riferimento_0409_p9.py', '--replay']]
    results = []
    with tempfile.TemporaryDirectory(prefix='mm227_replay_') as tmp:
        root = Path(tmp)
        with zipfile.ZipFile(cap) as z:
            for i in z.infolist(): safe(i.filename)
            z.extractall(root)
        before = {p.relative_to(root).as_posix(): digest(p) for p in root.rglob('*') if p.is_file()}
        env = os.environ.copy(); env.update(PYTHONDONTWRITEBYTECODE='1', PYTHONIOENCODING='utf-8')
        for cmd in commands:
            r = subprocess.run([sys.executable, '-B', str(root / cmd[0]), *cmd[1:]], cwd=tmp, env=env, text=True, encoding='utf-8', capture_output=True, timeout=600)
            results.append(dict(command=cmd, exit_code=r.returncode))
        after = {p.relative_to(root).as_posix(): digest(p) for p in root.rglob('*') if p.is_file()}
    result = dict(replays=results, unchanged=before == after, read_only_deposit=True)
    result['status'] = 'PASS' if all(r['exit_code'] == 0 for r in results) and before == after else 'FAIL'
    print(json.dumps(result, indent=2)); return 0 if result['status'] == 'PASS' else 1


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--archivi', action='store_true')
    ap.add_argument('--descrittore', action='store_true')
    ap.add_argument('--programma', action='store_true')
    ap.add_argument('--orfanotrofio', action='store_true', help='alias storico di --programma')
    ap.add_argument('--replay', action='store_true')
    a = ap.parse_args()
    sys.exit(programma() if (a.programma or a.orfanotrofio) else descrittore() if a.descrittore else replay() if a.replay else integrity(a.archivi))
