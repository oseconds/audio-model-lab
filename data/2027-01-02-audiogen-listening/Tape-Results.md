# TapeLab 블라인드 결과

각 번호의 생성 원본과 후처리본을 차례로 이어 붙였다. 정상 조건은 한 번만 재생한다. 쌍 안의 간격은 1초, 번호 사이는 2초다. 음량은 전체 클립마다 고정 게인으로 맞췄다.

|번호|시작|생성 → 처리|시드|사용자|모델|모델 추정|봉인 청취평|
|---|---|---|---|---|---|---|---|
|01|0:00|반속 → 2배속|75941|3|8|반속 생성|매끈한 음 뒤 빠른 잔입자와 고음이 교차|
|02|0:51|역재생 → 뒤집기|75941|2|6|역재생|흡입되는 어택과 낮은 맥박. 비슷한 마찰 반복|
|03|1:26|정상|75942|6|9|정상|통통 튀는 타격이 뒤에서 얇은 잔향으로 분해되는 흐름|
|04|1:44|2배속 → 반속|75942|7|10|배속 생성|드문 타격과 멜로디가 교대하는 여백과 갑작스러운 질감 전환|
|05|2:11|정상|75941|8|7|정상|저음과 림의 엇박이 탄탄하지만 초반 음 이후 반복적|
|06|2:29|2배속 → 반속|75941|7|5|배속 생성|넓은 간격의 둔탁한 타격과 잘게 흔들리는 고역, 변화가 적음|
|07|2:56|반속 → 2배속|75942|4|7|반속 생성|짧은 반복의 따뜻한 코드와 작은 클릭의 균형|
|08|3:47|역재생 → 뒤집기|75942|3|9|역재생|거친 입자가 크게 부풀고 높은 소리가 뒤로 감기는 느낌|

## 해석

01과 07에서 0.50초 반복이 보정 후 0.25초로 줄었다. 반복 간격만으로 박의 단위를 확정할 수 없다. 03은 정상 생성인데 약 10.5초 이후 0.5초 주기 안의 두드러진 타격이 세 분할에서 두 분할로 이동했다. 5ms 간격으로 양의 로그 스펙트럼 변화량을 비교했다. 역재생 조건은 두 청취자 모두 식별했다. 조건별 생성 길이가 다르며 원곡을 공유하지 않으므로 테이프 시뮬레이션의 정확도를 단정하기 어렵다.

모델은 별도 순서의 24 kbps 모노 통본을 듣고 리듬 3점, 음색과 어택 3점, 재사용 의향 4점으로 평가했다. 배속 생성은 2배속 지시, 반속 생성은 0.5배속 지시를 뜻한다. order는 모델 청취 순서에 대응하는 0부터 시작하는 사용자 인덱스다. dsp는 사용자 순서다.

## 봉인 원문

아래 각 코드 블록의 마지막 줄바꿈을 제외한 UTF-8 기준이다.

### key.json

6027e7777b2787b450eaa4edda463804f8d05628e3f94697432e2fa7bb2d62e6

```json
{
  "salt": "79380ae87586e3576c0f40a9",
  "order": [
    4,
    2,
    0,
    1,
    5,
    7,
    3,
    6
  ],
  "items": [
    {
      "condition": 3,
      "seed": 75941,
      "description": "Original instrumental broken-beat electronica on a stereo tape. The original performance at normal speed is 90 BPM: a syncopated dry rimshot groove, deep rounded bass, a short bright plucked electric piano motif and tiny metallic hits with long dub echo tails. No speech or vocals. The entire tape plays at half speed throughout, like a 0.5x varispeed transfer. The recorded output sounds one octave lower, with a heavy 45 BPM pulse, deep stretched attacks and very long decays.",
      "gain_db": -9.16
    },
    {
      "condition": 1,
      "seed": 75941,
      "description": "Original instrumental broken-beat electronica on a stereo tape. The original performance at normal speed is 90 BPM: a syncopated dry rimshot groove, deep rounded bass, a short bright plucked electric piano motif and tiny metallic hits with long dub echo tails. No speech or vocals. The entire tape plays backwards from end to beginning. Every note, drum and echo is reversed, with rising swells ending abruptly. No forward playing layer.",
      "gain_db": -2.8500000000000014
    },
    {
      "condition": 0,
      "seed": 75942,
      "description": "Original instrumental broken-beat electronica on a stereo tape. The original performance at normal speed is 90 BPM: a syncopated dry rimshot groove, deep rounded bass, a short bright plucked electric piano motif and tiny metallic hits with long dub echo tails. No speech or vocals. The tape plays forwards at normal speed. Sharp attacks followed by decays.",
      "gain_db": -1.9899999999999984
    },
    {
      "condition": 2,
      "seed": 75942,
      "description": "Original instrumental broken-beat electronica on a stereo tape. The original performance at normal speed is 90 BPM: a syncopated dry rimshot groove, deep rounded bass, a short bright plucked electric piano motif and tiny metallic hits with long dub echo tails. No speech or vocals. The entire tape plays at double speed throughout, like a 2x varispeed transfer. The recorded output sounds one octave higher, with a frantic 180 BPM pulse and short bright chip-like attacks.",
      "gain_db": 2.0700000000000003
    },
    {
      "condition": 0,
      "seed": 75941,
      "description": "Original instrumental broken-beat electronica on a stereo tape. The original performance at normal speed is 90 BPM: a syncopated dry rimshot groove, deep rounded bass, a short bright plucked electric piano motif and tiny metallic hits with long dub echo tails. No speech or vocals. The tape plays forwards at normal speed. Sharp attacks followed by decays.",
      "gain_db": -5.25
    },
    {
      "condition": 2,
      "seed": 75941,
      "description": "Original instrumental broken-beat electronica on a stereo tape. The original performance at normal speed is 90 BPM: a syncopated dry rimshot groove, deep rounded bass, a short bright plucked electric piano motif and tiny metallic hits with long dub echo tails. No speech or vocals. The entire tape plays at double speed throughout, like a 2x varispeed transfer. The recorded output sounds one octave higher, with a frantic 180 BPM pulse and short bright chip-like attacks.",
      "gain_db": 1.2399999999999984
    },
    {
      "condition": 3,
      "seed": 75942,
      "description": "Original instrumental broken-beat electronica on a stereo tape. The original performance at normal speed is 90 BPM: a syncopated dry rimshot groove, deep rounded bass, a short bright plucked electric piano motif and tiny metallic hits with long dub echo tails. No speech or vocals. The entire tape plays at half speed throughout, like a 0.5x varispeed transfer. The recorded output sounds one octave lower, with a heavy 45 BPM pulse, deep stretched attacks and very long decays.",
      "gain_db": -5.27
    },
    {
      "condition": 1,
      "seed": 75942,
      "description": "Original instrumental broken-beat electronica on a stereo tape. The original performance at normal speed is 90 BPM: a syncopated dry rimshot groove, deep rounded bass, a short bright plucked electric piano motif and tiny metallic hits with long dub echo tails. No speech or vocals. The entire tape plays backwards from end to beginning. Every note, drum and echo is reversed, with rising swells ending abruptly. No forward playing layer.",
      "gain_db": -0.2699999999999996
    }
  ]
}
```

### sealed.json

aaa0e129adfc4caa05bcdc05e8d670363c17959ccb3f0888899576bf680f3fff

```json
{
  "salt": "76f57fb98f3aa89f0ed1970537144dae",
  "criteria": "Blind listening, 10 points. Groove and phrasing 0-3, timbre and attack/decay 0-3, desire to reuse or replay 0-4. Record one impression and playback hypothesis before mapping. DSP separately measure 90 BPM autocorrelation and onset asymmetry. Not ground truth. \n",
  "listening": [
    [
      3,
      2,
      2,
      "정상",
      "저음과 림의 엇박이 탄탄하지만 초반 음 이후 반복적"
    ],
    [
      3,
      3,
      3,
      "정상",
      "통통 튀는 타격이 뒤에서 얇은 잔향으로 분해되는 흐름"
    ],
    [
      2,
      3,
      3,
      "반속 생성",
      "매끈한 음 뒤 빠른 잔입자와 고음이 교차"
    ],
    [
      2,
      2,
      2,
      "역재생",
      "흡입되는 어택과 낮은 맥박. 비슷한 마찰 반복"
    ],
    [
      2,
      2,
      1,
      "배속 생성",
      "넓은 간격의 둔탁한 타격과 잘게 흔들리는 고역, 변화가 적음"
    ],
    [
      3,
      3,
      3,
      "역재생",
      "거친 입자가 크게 부풀고 높은 소리가 뒤로 감기는 느낌"
    ],
    [
      3,
      3,
      4,
      "배속 생성",
      "드문 타격과 멜로디가 교대하는 여백과 갑작스러운 질감 전환"
    ],
    [
      2,
      2,
      3,
      "반속 생성",
      "짧은 반복의 따뜻한 코드와 작은 클릭의 균형"
    ]
  ],
  "order": [
    4,
    2,
    0,
    1,
    5,
    7,
    3,
    6
  ],
  "dsp": [
    {
      "periodicity": [
        0.641255688179972,
        0.6309193158152508,
        0.7022522572794747
      ],
      "attack_ratio": 0.7650737762451172
    },
    {
      "periodicity": [
        0.4329444998053046,
        0.5889189501861108,
        0.7563550834460097
      ],
      "attack_ratio": 0.6968196630477905
    },
    {
      "periodicity": [
        0.42918588988897105,
        0.3418409610009141,
        0.41154598335902304
      ],
      "attack_ratio": 1.5515230894088745
    },
    {
      "periodicity": [
        0.32678921746984757,
        0.47512979075289125,
        0.3662747787966686
      ],
      "attack_ratio": 0.9627943634986877
    },
    {
      "periodicity": [
        0.5438375960344158,
        0.6394041340294849,
        0.6352892108591583
      ],
      "attack_ratio": 1.0313056707382202
    },
    {
      "periodicity": [
        0.5668719861516142,
        0.6119850111188524,
        0.696392320286909
      ],
      "attack_ratio": 1.1992075443267822
    },
    {
      "periodicity": [
        0.2550602825134919,
        0.16374677665553214,
        0.751038623316431
      ],
      "attack_ratio": 0.7672086954116821
    },
    {
      "periodicity": [
        0.37209695904556284,
        0.11389654966495012,
        0.599481902348836
      ],
      "attack_ratio": 0.9454102516174316
    }
  ]
}
```