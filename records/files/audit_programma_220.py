"""Limited P5/P7 saved-result arithmetic; original P6/P8 tests. No refits."""
import hashlib,json,os,subprocess,sys,tempfile,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent
checks=[]
def ok(name,condition):
    checks.append(dict(check=name,passed=bool(condition)))
    if not condition:raise AssertionError(name)
def close(a,b):return abs(a-b)<1e-8
def read(z,path):return json.loads(z.read(path))

def main():
    with zipfile.ZipFile(ROOT/'MM_sviluppo_2.20_snapshot.zip') as z:
        prefix='sviluppo_2.20/p5_robustezza_fit_20260903_finale/'
        s=read(z,prefix+'summary.json');rows=read(z,prefix+'rows.json');fits=read(z,prefix+'fits.json')
        cases={'primary':set(),'wide':set(),'without_CamB':{'CamB'},'without_UGC07577':{'UGC07577'},
               'without_both':{'CamB','UGC07577'}}
        ok('P5: 153 unique rows',len(rows)==153==len({r['name'] for r in rows}))
        ok('P5: five declared scenarios',set(fits)==set(cases))
        ok('P5: recorded integration gate',s['integration']['pass'] and s['integration']['maximum_difference']<.1)
        for case,excluded in cases.items():
            use=[r for r in rows if r['name'] not in excluded]
            ok('P5 '+case+' sample count',len(use)==s[case]['n'])
            for a,b in [('rule','constant'),('rule','base')]:
                d=[r['B'][case][a]['logL']-r['B'][case][b]['logL'] for r in use]
                stored=s[case]['comparisons'][a+'-'+b]
                ok('P5 '+case+' '+a+'-'+b+' sums',close(sum(d),stored['sum']) and close(sum(d)/len(d),stored['mean']))
                ok('P5 '+case+' '+a+'-'+b+' fold sums',all(close(sum(v for r,v in zip(use,d) if r['fold']==f),stored['fold_sums'][f]) for f in range(5)))
        print('P5 recomputed primary rule-constant:',s['primary']['comparisons']['rule-constant']['sum'])
        print('P5 recomputed without-both rule-base:',s['without_both']['comparisons']['rule-base']['sum'])
    with zipfile.ZipFile(ROOT/'MM_cosmologia_EFT_TDG_2.20.zip') as z:
        prefix='programma_7_8/'
        s=read(z,prefix+'risultati_p7/planck_binned_diagonal_p7.json')
        for v in s['sources'].values():
            ok('P7 source hash '+v['file'],hashlib.sha256(z.read(prefix+'dati_p7/'+v['file'])).hexdigest()==v['sha256'])
        spectra=s['spectra'];total=s['combined_diagonal']
        ok('P7 198 selected bins',sum(x['bins_used'] for x in spectra.values())==198==total['bins_used'])
        for key,field in [('chi2_official_bestfit','chi2_diagonal_official_bestfit'),
                           ('chi2_aest_differential','chi2_diagonal_aest_differential'),('delta_chi2_diagonal','delta_chi2_diagonal')]:
            ok('P7 '+key+' sum',close(sum(x[field] for x in spectra.values()),total[key]))
        ok('P7 delta consistency',close(total['delta_chi2_diagonal'],total['chi2_aest_differential']-total['chi2_official_bestfit']))
        with tempfile.TemporaryDirectory(prefix='mm220_p6_p8_') as tmp:
            root=Path(tmp)
            take=['programma_6/dati_nane_marea_p6.csv','programma_6/verifica_nane_marea_p6.py',
                  prefix+'operatori_eft_p8_220.json',prefix+'verifica_base_operatori_uv_p8_220.py',
                  prefix+'verifica_power_counting_loop_p8_220.py']
            for name in take:z.extract(name,root)
            before={n:hashlib.sha256((root/n).read_bytes()).hexdigest() for n in take}
            env=os.environ.copy();env.update(PYTHONDONTWRITEBYTECODE='1',PYTHONIOENCODING='utf-8')
            for n in [x for x in take if x.endswith('.py')]:
                r=subprocess.run([sys.executable,'-B',str(root/n)],cwd=tmp,env=env,
                    text=True,encoding='utf-8',capture_output=True,timeout=180)
                print(r.stdout,end='');print(r.stderr,end='',file=sys.stderr)
                ok(n+' original test',r.returncode==0)
            after={p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in root.rglob('*') if p.is_file()}
            ok('P6/P8 extracted payload unchanged',before==after)
    result=dict(status='PASS',checks=checks,count=len(checks),scope='P5/P7 saved arithmetic and hashes; original P6 and two P8 tests only',
                refits=False,new_camb_spectra=False,full_program_recertification=False)
    print(json.dumps(result,indent=2));return 0
if __name__=='__main__':sys.exit(main())
