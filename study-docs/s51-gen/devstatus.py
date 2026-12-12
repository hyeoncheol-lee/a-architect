SLUG='s51-devstatus'
SPEC=dict(
 ifaces=[('I1','I점검주기','fc_i1')],
 layers=[('L1','system interaction',['FC']),
         ('L2','business logic',['CHK','JDG']),
         ('L3','system access',['DGW']),
         ('L5','«sidecar» shared data access',['MEM']),
         ('L4','data access',['REC'])],
 comps={
  'FC':('점검 주기 Front Controller',[('fc_i1','p점검주기: I점검주기'),('fc_r1','r상태점검'),('fc_m','r장비상태기록')]),
  'CHK':('상태 점검',[('chk_p','p상태점검: I상태점검'),('chk_j','r고장판정'),('chk_g','r장비상태'),('chk_m','r장비상태기록')]),
  'JDG':('고장 판정',[('jdg_p','p고장판정: I고장판정'),('jdg_m','r장비상태기록'),('jdg_d','r사용중지기록')]),
  'DGW':('장비 연동 Gateway',[('dgw_p','p장비상태: I장비상태'),('dgw_o','«REST» r장비연동[1]')]),
  'MEM':('장비 상태 관리',[('mem_p1','p장비상태기록: I장비상태기록'),('mem_p2','p장비상태기록: I장비상태기록'),('mem_p3','p장비상태기록: I장비상태기록'),('mem_o','«TCP» r메모리저장소[1]')]),
  'REC':('사용 중지 기록 관리',[('rec_p','p사용중지기록: I사용중지기록'),('rec_o','«SQL» rDB[1]')]),
 },
 sockets=[('S1','dgw_o'),('S2','mem_o'),('S3','rec_o')],
 edges=[('fc_r1','chk_p','I상태점검'),('chk_j','jdg_p','I고장판정'),('chk_g','dgw_p','I장비상태'),
  ('fc_m','mem_p1','I장비상태기록'),('chk_m','mem_p2','I장비상태기록'),('jdg_m','mem_p3','I장비상태기록'),('jdg_d','rec_p','I사용중지기록')],
 ldeps=[('L1','L2'),('L2','L3'),('L2','L5'),('L2','L4')],
 zw={'MEM':8},
)
