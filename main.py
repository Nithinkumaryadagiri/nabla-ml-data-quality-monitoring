def check(batch,baseline):
    alerts=[]; missing={k:round(v,3) for k,v in batch.get('missing_rate',{}).items()}
    for k,v in missing.items():
        if v>0.05: alerts.append(f'missing:{k}')
    drift={k:round(abs(batch['means'][k]-baseline['means'][k]),3) for k in baseline.get('means',{}) if k in batch.get('means',{})}
    for k,v in drift.items():
        if v>0.5: alerts.append(f'drift:{k}')
    return {'missing_rate':missing,'drift':drift,'alerts':alerts,'healthy':not alerts}
def demo(): return check({'missing_rate':{'age':0.01,'diagnosis':0.08},'means':{'age':52.0}},{'means':{'age':51.2}})

if __name__=='__main__':
    print(demo())
