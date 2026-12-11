"""Documents to publish: (group, file name, title or None to use the original's heading, repository, path)."""
R='pick-your-ai-'
DOCS=[]
def add(group,repo,path,name,title=None): DOCS.append((group,name,title,repo,path))
for p,n,t in [('CONTRIBUTING.md','contributing','Contributing'),('CODE_OF_CONDUCT.md','code-of-conduct',None),('SECURITY.md','security-policy','Security policy — organization files'),('SUPPORT.md','support','Support and decisions'),('docs/governance/ESCALATION.md','escalation','Escalation and current responsibility'),('docs/NAMING.md','naming-register',None)]: add('community','.github',p,n,t)
add('getting-started','Knowledge-Base','_MeMyselfandI/START-HERE.md','start-here')
add('getting-started','Knowledge-Base','_MeMyselfandI/community/how-to-contribute.md','how-to-contribute')
add('getting-started','Knowledge-Base','documents/build/sources/user-onboarding.md','user-onboarding','User onboarding')
add('getting-started',R+'volunteers','docs/volunteer-guide.md','volunteer-guide')
add('getting-started',R+'volunteers','docs/conduct.md','volunteer-conduct')
S=R+'sustainability'
add('policies',S,'docs/policies/vendor-neutrality-and-sponsorship-ethics-draft.md','vendor-neutrality-and-sponsorship-ethics-draft')
add('policies',S,'docs/operations/financial-controls-draft.md','financial-controls-draft','Financial controls and restricted-fund procedure — draft')
add('policies',S,'docs/nonprofit/formation-governance-checklist.md','nonprofit-formation-checklist')
add('policies',S,'docs/nonprofit/structure-decision-brief.md','nonprofit-structure-brief')
add('policies',R+'leaderboard','docs/metric-recognition-policy.md','leaderboard-recognition-policy')
for k,ps in {'catalog-pipeline':['charter','GOVERNANCE'],'datasets':['charter','GOVERNANCE'],'papers':['charter','EDITORIAL_GOVERNANCE'],'sustainability':['charter'],'leaderboard':['GOVERNANCE'],'research':['governance']}.items():
    for p in ps:
        l=k.replace('-',' ').capitalize() if k!='catalog-pipeline' else 'Catalog Pipeline'
        kind='charter' if p=='charter' else 'editorial governance' if 'EDIT' in p else 'governance'
        add('charters-and-governance',R+k,f'docs/{p}.md',f'{k}-{kind.replace(" ","-")}',f'{l} {kind}')
L={'research':'Research','applications':'Applications','datasets':'Datasets','papers':'Papers'}
for k,l in L.items(): add('research-methods',R+k,'docs/RESEARCH_METHOD.md',f'{k}-method',f'{l} research method' if k!='research' else 'Research method')
add('research-methods',R+'research','docs/RESEARCH_WORKFLOW.md','research-workflow','Research submissions')
add('research-methods',R+'applications','docs/RESEARCH_WORKFLOW.md','applications-workflow','Applications research workflow')
add('research-methods',S,'docs/research-methodology.md','sustainability-method','Sustainability research methodology')
for p,t in [('README','Website operations'),('backup-and-rollback','Website backup and rollback'),('deployment-runbook','Website deployment runbook'),('dns-and-ssl','Website DNS, SSL, redirects and caching'),('environment-variables','Website environment variables'),('release-procedure','Website release procedure'),('troubleshooting','Website troubleshooting')]: add('website-operations',R+'website',f'docs/operations/{p}.md','overview' if p=='README' else p,t)
for p in ('quarantine','source-outage'): add('catalog-pipeline-runbooks',R+'catalog-pipeline',f'docs/runbooks/{p}.md',p)
for p in ('backup-and-recovery','capacity-envelope','deployment','monitoring','troubleshooting'): add('asset-discovery-operations','universal-asset-discovery',f'docs/operations/{p}.md',p,'Asset discovery: '+p.replace('-',' '))
add('asset-discovery-operations','universal-asset-discovery','docs/product/quickstart.md','quickstart','Asset discovery: quickstart')
T={'sustainability':'application-approval award-report benefit-obligation-record dashboard-review financial-control-record freshness-review outreach-draft provider-research public-benefit-observation research-issue risk-register sponsorship-neutrality-review','papers':'claim correction-event handoff identity-resolution reproducibility-assessment research-note review-checklist source-rights','applications':'conflict-record discovery-log research-note trust-assessment','datasets':'dataset-proposal source-use-review work-package-acceptance','research':'market-research-note research-note rule-proposal'}
for k,v in T.items():
    for n in v.split(): add(f'templates/{k}',R+k,f'templates/{n}.md',n,f'{k.capitalize()}: {n.replace("-"," ")} template')
for k in 'catalog-pipeline cloud-agents datasets hardware market marketing research schema sustainability voice-builder website'.split():
    l=k.replace('-',' ').capitalize()
    add('glossaries',R+k,'GLOSSARY.md',k,f'{l} glossary')
    add('roadmaps',R+k,'docs/roadmap.md' if k in('research','sustainability') else 'ROADMAP.md',k,f'{l} vocabulary roadmap' if k in ('hardware','cloud-agents') else f'{l} roadmap')
