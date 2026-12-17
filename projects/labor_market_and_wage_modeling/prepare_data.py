"""Responsibility: Pinned PNAD snapshot acquisition and bounded private reconstruction.
Boundaries: Explicit invocation only; never called by the report or saved-evidence notebook.
"""
from pathlib import Path
from hashlib import sha256
import re, zipfile, os, shutil
import numpy as np
from data_acquisition.snapshots import Resource, acquire, verify_snapshot
WIDTH, ROWS, CHUNK = 3478, 533366, 4096
FIELDS=['Ano', 'Trimestre', 'UF', 'UPA', 'Estrato', 'V1008', 'V1014', 'V1016', 'V1022', 'V1023', 'V1027', 'V1028', 'V2003', 'V2007', 'V2009', 'V2010', 'VD3004', 'VD3005', 'VD3006', 'VD4001', 'VD4002', 'VD4009', 'VD4010', 'VD4011', 'VD4012', 'VD4016', 'VD4019', 'VD4031', 'V4039', 'V4029']
REPS=['V1028001', 'V1028002', 'V1028003', 'V1028004', 'V1028005', 'V1028006', 'V1028007', 'V1028008', 'V1028009', 'V1028010', 'V1028011', 'V1028012', 'V1028013', 'V1028014', 'V1028015', 'V1028016', 'V1028017', 'V1028018', 'V1028019', 'V1028020', 'V1028021', 'V1028022', 'V1028023', 'V1028024', 'V1028025', 'V1028026', 'V1028027', 'V1028028', 'V1028029', 'V1028030', 'V1028031', 'V1028032', 'V1028033', 'V1028034', 'V1028035', 'V1028036', 'V1028037', 'V1028038', 'V1028039', 'V1028040', 'V1028041', 'V1028042', 'V1028043', 'V1028044', 'V1028045', 'V1028046', 'V1028047', 'V1028048', 'V1028049', 'V1028050', 'V1028051', 'V1028052', 'V1028053', 'V1028054', 'V1028055', 'V1028056', 'V1028057', 'V1028058', 'V1028059', 'V1028060', 'V1028061', 'V1028062', 'V1028063', 'V1028064', 'V1028065', 'V1028066', 'V1028067', 'V1028068', 'V1028069', 'V1028070', 'V1028071', 'V1028072', 'V1028073', 'V1028074', 'V1028075', 'V1028076', 'V1028077', 'V1028078', 'V1028079', 'V1028080', 'V1028081', 'V1028082', 'V1028083', 'V1028084', 'V1028085', 'V1028086', 'V1028087', 'V1028088', 'V1028089', 'V1028090', 'V1028091', 'V1028092', 'V1028093', 'V1028094', 'V1028095', 'V1028096', 'V1028097', 'V1028098', 'V1028099', 'V1028100', 'V1028101', 'V1028102', 'V1028103', 'V1028104', 'V1028105', 'V1028106', 'V1028107', 'V1028108', 'V1028109', 'V1028110', 'V1028111', 'V1028112', 'V1028113', 'V1028114', 'V1028115', 'V1028116', 'V1028117', 'V1028118', 'V1028119', 'V1028120', 'V1028121', 'V1028122', 'V1028123', 'V1028124', 'V1028125', 'V1028126', 'V1028127', 'V1028128', 'V1028129', 'V1028130', 'V1028131', 'V1028132', 'V1028133', 'V1028134', 'V1028135', 'V1028136', 'V1028137', 'V1028138', 'V1028139', 'V1028140', 'V1028141', 'V1028142', 'V1028143', 'V1028144', 'V1028145', 'V1028146', 'V1028147', 'V1028148', 'V1028149', 'V1028150', 'V1028151', 'V1028152', 'V1028153', 'V1028154', 'V1028155', 'V1028156', 'V1028157', 'V1028158', 'V1028159', 'V1028160', 'V1028161', 'V1028162', 'V1028163', 'V1028164', 'V1028165', 'V1028166', 'V1028167', 'V1028168', 'V1028169', 'V1028170', 'V1028171', 'V1028172', 'V1028173', 'V1028174', 'V1028175', 'V1028176', 'V1028177', 'V1028178', 'V1028179', 'V1028180', 'V1028181', 'V1028182', 'V1028183', 'V1028184', 'V1028185', 'V1028186', 'V1028187', 'V1028188', 'V1028189', 'V1028190', 'V1028191', 'V1028192', 'V1028193', 'V1028194', 'V1028195', 'V1028196', 'V1028197', 'V1028198', 'V1028199', 'V1028200']
RESOURCES=[{'source_id': 'ibge_pnad_continua', 'release': '2026q3', 'resource_id': 'microdata', 'url': 'https://ftp.ibge.gov.br/Trabalho_e_Rendimento/Pesquisa_Nacional_por_Amostra_de_Domicilios_continua/Trimestral/Microdados/2026/PNADC_032026.zip', 'filename': 'PNADC_032026.zip', 'terms_url': 'https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html', 'attribution': 'IBGE — Pesquisa Nacional por Amostra de Domicílios Contínua (PNAD Contínua), terceiro trimestre de 2026; public-use source, local research only pending redistribution review.', 'max_bytes': 419430400, 'expected_sha256': 'b4ec8981317d2959bd7822a6f5a5e9f9a143207a88c4b36bbbe1e3298803af3d'}, {'source_id': 'ibge_pnad_continua', 'release': '2026q3', 'resource_id': 'layout', 'url': 'https://ftp.ibge.gov.br/Trabalho_e_Rendimento/Pesquisa_Nacional_por_Amostra_de_Domicilios_continua/Trimestral/Microdados/Documentacao/Dicionario_e_input_20221031.zip', 'filename': 'Dicionario_e_input_20221031.zip', 'terms_url': 'https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html', 'attribution': 'IBGE — Pesquisa Nacional por Amostra de Domicílios Contínua (PNAD Contínua), terceiro trimestre de 2026; public-use source, local research only pending redistribution review.', 'max_bytes': 8388608, 'expected_sha256': '691ce2acd94e805741c71ea699888ad628a5fb5cbf1037fdf9626eba6b99cadc'}, {'source_id': 'ibge_pnad_continua', 'release': '2026q3', 'resource_id': 'dictionary', 'url': 'https://ftp.ibge.gov.br/Trabalho_e_Rendimento/Pesquisa_Nacional_por_Amostra_de_Domicilios_continua/Trimestral/Microdados/Documentacao/Variaveis_PNADC_Trimestral.xls', 'filename': 'Variaveis_PNADC_Trimestral.xls', 'terms_url': 'https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html', 'attribution': 'IBGE — Pesquisa Nacional por Amostra de Domicílios Contínua (PNAD Contínua), terceiro trimestre de 2026; public-use source, local research only pending redistribution review.', 'max_bytes': 8388608, 'expected_sha256': '98541d22b6f3ab4fb89ea21ce387e36b6d1e489a47a47823df314d7980dbc2bd'}, {'source_id': 'ibge_pnad_continua', 'release': '2026q3', 'resource_id': 'deflators', 'url': 'https://ftp.ibge.gov.br/Trabalho_e_Rendimento/Pesquisa_Nacional_por_Amostra_de_Domicilios_continua/Trimestral/Microdados/Documentacao/Deflatores.zip', 'filename': 'Deflatores.zip', 'terms_url': 'https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html', 'attribution': 'IBGE — Pesquisa Nacional por Amostra de Domicílios Contínua (PNAD Contínua), terceiro trimestre de 2026; public-use source, local research only pending redistribution review.', 'max_bytes': 16777216, 'expected_sha256': 'e5f2f0b1afbad1cdc29cac0ea2c3f9b09a477aa5b90354b1d36cd243abd5e77b'}, {'source_id': 'ibge_pnad_continua', 'release': '2026q3', 'resource_id': 'deflator_guide', 'url': 'https://ftp.ibge.gov.br/Trabalho_e_Rendimento/Pesquisa_Nacional_por_Amostra_de_Domicilios_continua/Trimestral/Microdados/Documentacao/PNADcIBGE_Deflator_Trimestral.pdf', 'filename': 'PNADcIBGE_Deflator_Trimestral.pdf', 'terms_url': 'https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html', 'attribution': 'IBGE — Pesquisa Nacional por Amostra de Domicílios Contínua (PNAD Contínua), terceiro trimestre de 2026; public-use source, local research only pending redistribution review.', 'max_bytes': 8388608, 'expected_sha256': '57f8fad94fef7a84d71626448e5c8f0345c7fcb3f850c2f3ea01fe05aae2569b'}, {'source_id': 'ibge_pnad_continua', 'release': '2026q3', 'resource_id': 'keys', 'url': 'https://ftp.ibge.gov.br/Trabalho_e_Rendimento/Pesquisa_Nacional_por_Amostra_de_Domicilios_continua/Trimestral/Microdados/Documentacao/Chaves_PNADC.pdf', 'filename': 'Chaves_PNADC.pdf', 'terms_url': 'https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html', 'attribution': 'IBGE — Pesquisa Nacional por Amostra de Domicílios Contínua (PNAD Contínua), terceiro trimestre de 2026; public-use source, local research only pending redistribution review.', 'max_bytes': 8388608, 'expected_sha256': 'ca3cb410fe88ca462bd0276250e8146a35a36f6280606e5685415a859d9434e1'}]
HABITUAL_FACTORS={'11': 1.0, '12': 1.0, '13': 1.0, '14': 1.0, '15': 1.0, '16': 1.0, '17': 1.0, '21': 1.0, '22': 1.0, '23': 1.0, '24': 1.0, '25': 1.0, '26': 1.0, '27': 1.0, '28': 1.0, '29': 1.0, '31': 1.0, '32': 1.0, '33': 1.0, '35': 1.0, '41': 1.0, '42': 1.0, '43': 1.0, '50': 1.0, '51': 1.0, '52': 1.0, '53': 1.0}
RAW_SHA256='aba7ad20a1b1782507c592f40af489da245c4d532fea7b339405b881d56c909e'
def require(ok, message):
    if not ok: raise RuntimeError(message)

def parse_layout(raw):
    out={}
    for line in raw.decode('latin1').splitlines():
        if not line.startswith('@'): continue
        m=re.fullmatch(r'@(\d+)\s+(\w+)\s+(\$?)(\d+)\.\s*/\*\s*(.*?)\s*\*/\s*',line)
        require(m is not None,f'Unrecognized SAS input line: {line}')
        pos,name,typ,width,desc=m.groups(); require(name not in out,'Duplicate field')
        require(int(width)>0, 'Nonpositive SAS field width')
        out[name]={'start':int(pos),'width':int(width),'type':'character' if typ else 'numeric','description':desc}
    covered=[p for a in out.values() for p in range(a['start'],a['start']+a['width'])]
    require(len(out)==420 and covered==list(range(1,WIDTH+1)),'SAS layout not exact contiguous 3478-byte contract')
    require(set(FIELDS+REPS)<=set(out),'Required variables missing')
    require(all(out[n]['width']==15 and out[n]['start']==out[REPS[0]]['start']+15*i for i,n in enumerate(REPS)),'Replicate layout not contiguous')
    return out

def make_dtype(layout):
    import numpy as np
    return np.dtype({'names':FIELDS,'formats':[f'S{layout[n]["width"]}' for n in FIELDS],
                     'offsets':[layout[n]['start']-1 for n in FIELDS],'itemsize':WIDTH})

def decode_chunk(lines, layout):
    import numpy as np
    require(all(len(s)==WIDTH for s in lines),'Unexpected record width')
    buf=b''.join(lines)
    records=np.frombuffer(buf,dtype=make_dtype(layout))
    rep_text=np.ndarray((len(lines),200),dtype='S15',buffer=buf,offset=layout[REPS[0]]['start']-1,strides=(WIDTH,15))
    # Weights are documented with eight decimal places. Do not silently assume an implied scale.
    require((np.char.find(rep_text,b'.')==6).all(), 'Replicate weight decimal representation requires review')
    for name in ('V1027','V1028'):
        text=records[name]; require((np.char.find(text,b'.')==6).all(), f'{name} decimal representation requires review')
    reps=rep_text.astype(np.float64)
    require(np.isfinite(reps).all() and (reps>=0).all(),'Invalid replicate weight')
    return records,reps

def snapshots(root, *, download=False):
    """Return six exact verified snapshots. Network is opt-in."""
    root=Path(root).expanduser().resolve(); out={}
    for values in RESOURCES:
        r=Resource(**values); p=root/r.source_id/r.release/r.resource_id/r.expected_sha256
        if download: p=acquire(r,root)
        verify_snapshot(p,r); out[r.resource_id]=p/r.filename
    return out

def reconstruct(root, destination):
    """Stage selected fields and weights under a NEW private directory outside Git.
    The deflator mapping is pinned to the authenticated Q3 2026 documentation;
    all 27 habitual factors are 1.0 for this release. No historical extrapolation.
    """
    source=snapshots(root);target=Path(destination).expanduser().resolve()
    require(not target.exists() and not any((p/'.git').exists() for p in (target,*target.parents)),'Choose a new private destination outside Git')
    require(target.parent.is_dir() and shutil.disk_usage(target.parent).free>=2*1024**3,'Missing parent or insufficient disk')
    target.mkdir(mode=0o700)
    with zipfile.ZipFile(source['layout']) as z: layout=parse_layout(z.read('input_PNADC_trimestral.sas'))
    base=np.lib.format.open_memmap(target/'selected_fields.npy',mode='w+',dtype=[(n,f'S{layout[n]["width"]}') for n in FIELDS],shape=(ROWS,))
    weights=np.lib.format.open_memmap(target/'replicate_weights.npy',mode='w+',dtype=np.float64,shape=(ROWS,200))
    h=sha256(); total=0
    def consume(lines):
        nonlocal total
        a,r=decode_chunk(lines,layout); end=total+len(a);require(end<=ROWS,'Too many records')
        require(np.all(a['Ano']==b'2026') and np.all(a['Trimestre']==b'3'),'Unexpected period')
        for n in FIELDS:base[n][total:end]=a[n]
        weights[total:end]=r;total=end
    with zipfile.ZipFile(source['microdata']) as z:
        require(z.namelist()==['PNADC_032026.txt'],'Unexpected archive member')
        lines=[]
        with z.open('PNADC_032026.txt') as f:
            for raw in f:
                h.update(raw);lines.append(raw.rstrip(b'\r\n'))
                if len(lines)==CHUNK:consume(lines);lines=[]
            if lines:consume(lines)
    require(total==ROWS and h.hexdigest()==RAW_SHA256,'Raw member hash or rows differ')
    base.flush();weights.flush();del base,weights
    return np.load(target/'selected_fields.npy',mmap_mode='r',allow_pickle=False),np.load(target/'replicate_weights.npy',mmap_mode='r',allow_pickle=False),dict(HABITUAL_FACTORS)
