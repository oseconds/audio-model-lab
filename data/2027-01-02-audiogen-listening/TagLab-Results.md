# TagLab 블라인드 청취 결과

청취 조건은 묶음별로 섞었다. X의 다섯 개는 개별로 먼저 들었다. 모델은 모노로 변환한 통본을 연속 구간으로 나눠 듣고 주관 평을 고정했다. 이후 저비트레이트 MP3 통본으로 재확인했다. DSP는 120 BPM 주기성 4점, 구간 변화 3점, 활성 프레임 3점으로 계산했다. X에는 템포를 지시하지 않았다.

M의 첫 청취본은 RMS 약 −20 dBFS로 맞췄다. 표는 첫 통본의 곡별 LUFS-I다. 재청취본은 원본 순서로 고정 게인만 조절했다. MP3 재측정 결과 −20.00~−19.99 LUFS-I였다.

## X

|번호|조건|시드|사용자|모델 청취|DSP|LUFS-I|봉인한 모델 청취평|
|---|---|---|---|---|---|---|---|
|X01|ASCII|75942|6|7|6.24|—|공간에 띄운 맑은 음과 저역의 충격이 대비된다. 끝 여백이 길다.|
|X02|이모지|75941|5|8|7.53|—|금속성 딸랑임부터 휘어지는 전자음과 저음까지 전환이 재치 있다. 다소 붐빈다.|
|X03|랜덤 문자열|75942|2|6|4.98|—|낮게 울리는 공간과 드문 마찰음이 긴장을 유지하지만 후반 이음이 튄다.|
|X04|ASCII|75941|3|9|6.65|—|미세한 마찰과 끊기는 소리가 선율로 번지고 크게 가라앉는 흐름이 인상적이다.|
|X05|이모지|75942|8|7|7.16|—|묵직한 박과 위에서 휘는 밝은 신스가 선명하다. 반복 이후 변화가 아쉽다.|
|X06|랜덤 문자열|75941|4|8|4.48|—|작은 물체의 굴러가는 질감과 뒤의 통 울림이 리듬처럼 이어진다.|

모델 청취 순서  X02 → X01 → X04 → X03 → X05 → X06

## M

|번호|조건|시드|사용자|모델 청취|DSP|LUFS-I|봉인한 모델 청취평|
|---|---|---|---|---|---|---|---|
|M01|Musicbed|75942|4|8|6.9|-21.86|낮게 흐르는 플럭 위로 잘게 갈라지는 후반 레이어가 매력적이다.|
|M02|Artlist|75942|6|8|5.66|-20.57|짧은 선율과 비워둔 박의 대비가 경쾌하고 편집 지점이 뚜렷하다.|
|M03|카탈로그|75941|5|8|7.82|-20.11|각진 플럭과 클랩의 대비가 강하고 마지막 잔향이 장면을 닫아준다.|
|M04|추천 수치|75942|6|9|6.37|-21.88|낮은 저음에서 시작해 섬세한 음들이 점차 촘촘해지며 화면 전환을 이끌 것 같다.|
|M05|Splice|75941|5|5|6.61|-19.73|앞에 튀는 높은 음과 강한 타격이 기억에 남지만 금세 피로하다.|
|M06|DAW|75941|5|5|6.34|-20.07|스냅과 두 음의 여백은 뚜렷하나 전개가 적다.|
|M07|카탈로그|75942|7|6|8.3|-20.16|직선적인 드럼에서 중반에 소리가 들어오는 시점이 좋지만 도입부가 길다.|
|M08|DAW|75942|4|6|6.94|-21.12|절제된 드럼에 뒤늦게 낮은 선율이 붙는다. 전반부가 단조롭다.|
|M09|Musicbed|75941|6|7|6.19|-20.38|부드러운 반복 위의 선명한 스네어가 안정적이나 후반 변화가 작다.|
|M10|추천 수치|75941|4|7|6.89|-20.01|둥근 두드림과 고음의 교대가 가볍고 안정적이다.|
|M11|Splice|75942|3|8|6.75|-21.85|물방울 같은 플럭과 드문 날카로운 타격의 원근감이 좋다.|
|M12|Artlist|75941|2|7|6.73|-19.41|빠른 플럭의 굴곡과 짧은 타격이 잘 맞고 반복이 다소 일찍 읽힌다.|

모델 청취 순서  M01 → M06 → M12 → M07 → M10 → M04 → M03 → M08 → M09 → M02 → M05 → M11

## 실제 입력

빈 문자열을 넣은 요청은 설정 검증에서 거절됐다. 모든 유효 조건에 16초와 시드 75941, 75942를 적용했다. 형식별로 정보량과 내용도 달라서 형식 자체의 효과를 분리할 수 없다.

### 랜덤 문자열

```text
b3AArRRNIUD5aI4H3H5HAiki3jBm7aSH
```

### 이모지

```text
🪩✨👠📸🖤🌃💎🪩
```

### ASCII

```text
|x...x...x...x...|..o...o...o...o.|*---*---*---*---|
```

### Splice

```text
electronic, fashion, cool, sleek, minimal, synth pluck, sub bass, crisp drums, full instrumental loop, 120 bpm, D minor
```

### Artlist

```text
Genre: Minimal electronic. Mood: Cool, sleek. Video Theme: Fashion campaign. Instruments: Synth pluck, sub bass, crisp drums. Tempo: 120 BPM. Key: D minor. Instrumental.
```

### Musicbed

```text
Genre: Minimal electronic. Attributes: Sleek, cool, fashion. Energy: Medium. Build: Subtle lift. Instruments: Plucked synth, sub bass, crisp drums. Vocals: None. BPM: 120. Key: D minor.
```

### 카탈로그

```text
Title: Chrome Walk. Description: Cool minimal electronic plucks, sub bass and crisp drums with a sleek lift. Usage: Fashion campaign. Version: 16 second instrumental cut. 120 BPM, D minor.
```

### 추천 수치

```text
Genre: Minimal electronic | Context: Fashion | Mood: Cool, sleek | Synth pluck, sub bass, crisp drums | BPM: 120 | Key: D minor | Energy: 0.63 | Danceability: 0.82 | Valence: 0.44 | Instrumentalness: 1.0
```

### DAW

```text
Session: Sleek Fashion / Cool minimal electronic instrumental. 120 BPM | D minor | 8 bars. Track 01 - Crisp drums. Track 02 - Sub bass. Track 03 - Synth pluck. Master - subtle lift.
```

## key.json

SHA-256  6f5b19f1568817b20d9f56d6cdecf6d38404a607d580137302dc219aed87f834

아래 JSON의 마지막 줄바꿈을 제외한 UTF-8 바이트 기준이다.

```json
{
  "salt": "0bb96959e6ffe97cc8034071a4942e20",
  "key": [
    {
      "id": "M01",
      "condition": 6,
      "seed": 75942,
      "description": "Genre: Minimal electronic. Attributes: Sleek, cool, fashion. Energy: Medium. Build: Subtle lift. Instruments: Plucked synth, sub bass, crisp drums. Vocals: None. BPM: 120. Key: D minor.",
      "gain": 0.7161747580527563,
      "sha256": "e9e127d1b51b0c9af1bb394952b18720babdba2f4e140c42c00d67cc59f089a9"
    },
    {
      "id": "M02",
      "condition": 5,
      "seed": 75942,
      "description": "Genre: Minimal electronic. Mood: Cool, sleek. Video Theme: Fashion campaign. Instruments: Synth pluck, sub bass, crisp drums. Tempo: 120 BPM. Key: D minor. Instrumental.",
      "gain": 0.8025167170079862,
      "sha256": "f4979522e7b8c4e7ab84518ec31d00137d939565a35e4aa7cda00eca6edd8822"
    },
    {
      "id": "M03",
      "condition": 7,
      "seed": 75941,
      "description": "Title: Chrome Walk. Description: Cool minimal electronic plucks, sub bass and crisp drums with a sleek lift. Usage: Fashion campaign. Version: 16 second instrumental cut. 120 BPM, D minor.",
      "gain": 1.164037340061232,
      "sha256": "b770853b669690dbb47583d682818a9d717b8f4c2022a580563f8abc9ab77d1f"
    },
    {
      "id": "M04",
      "condition": 8,
      "seed": 75942,
      "description": "Genre: Minimal electronic | Context: Fashion | Mood: Cool, sleek | Synth pluck, sub bass, crisp drums | BPM: 120 | Key: D minor | Energy: 0.63 | Danceability: 0.82 | Valence: 0.44 | Instrumentalness: 1.0",
      "gain": 0.43090606183044544,
      "sha256": "dc017f2a9de62a23a072fe9c3114525169e37b07d722e3eefb1deb1031c9684e"
    },
    {
      "id": "M05",
      "condition": 4,
      "seed": 75941,
      "description": "electronic, fashion, cool, sleek, minimal, synth pluck, sub bass, crisp drums, full instrumental loop, 120 bpm, D minor",
      "gain": 0.6455559683394565,
      "sha256": "01469391efeecafd473554e50f67906271227304a772fc63120cfb681027b62a"
    },
    {
      "id": "M06",
      "condition": 9,
      "seed": 75941,
      "description": "Session: Sleek Fashion / Cool minimal electronic instrumental. 120 BPM | D minor | 8 bars. Track 01 - Crisp drums. Track 02 - Sub bass. Track 03 - Synth pluck. Master - subtle lift.",
      "gain": 0.6768902831032776,
      "sha256": "d229c92098ea34b7afacb32bab833cf69125ab2699290f003c76d4aa840f2352"
    },
    {
      "id": "M07",
      "condition": 7,
      "seed": 75942,
      "description": "Title: Chrome Walk. Description: Cool minimal electronic plucks, sub bass and crisp drums with a sleek lift. Usage: Fashion campaign. Version: 16 second instrumental cut. 120 BPM, D minor.",
      "gain": 1.0397487067335172,
      "sha256": "3ed46219a1ad6b0b493649f95151e154980bc4621cbbe55275e66a04731dc8d4"
    },
    {
      "id": "M08",
      "condition": 9,
      "seed": 75942,
      "description": "Session: Sleek Fashion / Cool minimal electronic instrumental. 120 BPM | D minor | 8 bars. Track 01 - Crisp drums. Track 02 - Sub bass. Track 03 - Synth pluck. Master - subtle lift.",
      "gain": 0.8016306970639747,
      "sha256": "2a6f2f477c58bd1643d036b7e7ee40cbd6f1b9ae063be1556560ddc9a507ad80"
    },
    {
      "id": "M09",
      "condition": 6,
      "seed": 75941,
      "description": "Genre: Minimal electronic. Attributes: Sleek, cool, fashion. Energy: Medium. Build: Subtle lift. Instruments: Plucked synth, sub bass, crisp drums. Vocals: None. BPM: 120. Key: D minor.",
      "gain": 0.7943741280307289,
      "sha256": "788c5f7331a0df016f30f5967e1c72ccf7be4748fbd0cadb6e4816eb06381e61"
    },
    {
      "id": "M10",
      "condition": 8,
      "seed": 75941,
      "description": "Genre: Minimal electronic | Context: Fashion | Mood: Cool, sleek | Synth pluck, sub bass, crisp drums | BPM: 120 | Key: D minor | Energy: 0.63 | Danceability: 0.82 | Valence: 0.44 | Instrumentalness: 1.0",
      "gain": 0.50680962606669,
      "sha256": "a1e432c624a4f0efc6b404dc5b06f2d73d874ba7be7536bb22ac025b28715e7f"
    },
    {
      "id": "M11",
      "condition": 4,
      "seed": 75942,
      "description": "electronic, fashion, cool, sleek, minimal, synth pluck, sub bass, crisp drums, full instrumental loop, 120 bpm, D minor",
      "gain": 0.49882027925595496,
      "sha256": "807250db02bc10e7a20c2b26140efbdacdf7834bfefaf2516d51d979cfb1c063"
    },
    {
      "id": "M12",
      "condition": 5,
      "seed": 75941,
      "description": "Genre: Minimal electronic. Mood: Cool, sleek. Video Theme: Fashion campaign. Instruments: Synth pluck, sub bass, crisp drums. Tempo: 120 BPM. Key: D minor. Instrumental.",
      "gain": 0.6522856376644897,
      "sha256": "ed7bdd3847a9d813c47f8205f7bf41f6bc552babe5a4fbcc7853c80497754fd0"
    },
    {
      "id": "X01",
      "condition": 3,
      "seed": 75942,
      "description": "|x...x...x...x...|..o...o...o...o.|*---*---*---*---|",
      "gain": 1.6340007668230219,
      "sha256": "c9fad3230de6537b7e84719e87bfc7b56d75ac6b3cc5512a99fa7bca96b23d89"
    },
    {
      "id": "X02",
      "condition": 2,
      "seed": 75941,
      "description": "🪩✨👠📸🖤🌃💎🪩",
      "gain": 1.322074757111582,
      "sha256": "9071bba0a1cd52b8c86319eb7101ae2fcadeacd1990ef92bbef2944e0cecb632"
    },
    {
      "id": "X03",
      "condition": 1,
      "seed": 75942,
      "description": "b3AArRRNIUD5aI4H3H5HAiki3jBm7aSH",
      "gain": 1.8198378285702606,
      "sha256": "981e30fc448179490a37563ec21c22fe9fe41b3e77753934c05cf758eba93406"
    },
    {
      "id": "X04",
      "condition": 3,
      "seed": 75941,
      "description": "|x...x...x...x...|..o...o...o...o.|*---*---*---*---|",
      "gain": 1.0166590945499496,
      "sha256": "d7c2594e969befb352428f2a103e1d43d76ab4c4f3680bf1ece7becd9b06f8b7"
    },
    {
      "id": "X05",
      "condition": 2,
      "seed": 75942,
      "description": "🪩✨👠📸🖤🌃💎🪩",
      "gain": 1.4128900245997191,
      "sha256": "f5d24445ded800ea76bed9b7e7d2b888fad273390d128c07e73734d9f7b52bbd"
    },
    {
      "id": "X06",
      "condition": 1,
      "seed": 75941,
      "description": "b3AArRRNIUD5aI4H3H5HAiki3jBm7aSH",
      "gain": 0.6536708529033163,
      "sha256": "f42285e6102885602893e4246c48daee4b566de301023bc0511d5f4e9b9ebed3"
    }
  ]
}
```

## sealed.json

SHA-256  e407a180f2bdcd0f8dd9149de1ba6e0af249973c59ee9ade1054dcd20a481e7b

아래 JSON의 마지막 줄바꿈을 제외한 UTF-8 바이트 기준이다.

```json
{
  "rubric": "120 BPM onset correlation 4, 4s spectral change 3, active frames 3. Exploratory signal proxies only.",
  "salt": "ef284f554ee7cddaba7c52d4a90c7efa",
  "scores": [
    {
      "id": "M01",
      "pulse": 3.302986203596874,
      "change": 0.7903084227577306,
      "active": 2.80875,
      "total": 6.9
    },
    {
      "id": "M02",
      "pulse": 2.236664935437323,
      "change": 0.5756388951975544,
      "active": 2.844375,
      "total": 5.66
    },
    {
      "id": "M03",
      "pulse": 3.2261053202070786,
      "change": 1.7561989630486077,
      "active": 2.8425000000000002,
      "total": 7.82
    },
    {
      "id": "M04",
      "pulse": 2.837037964568377,
      "change": 0.8524644941561672,
      "active": 2.685,
      "total": 6.37
    },
    {
      "id": "M05",
      "pulse": 3.3802612996847468,
      "change": 0.23292452085912974,
      "active": 2.99625,
      "total": 6.61
    },
    {
      "id": "M06",
      "pulse": 2.6708958543170254,
      "change": 0.6732674698786169,
      "active": 2.99625,
      "total": 6.34
    },
    {
      "id": "M07",
      "pulse": 3.0123988806881017,
      "change": 2.7719574928310085,
      "active": 2.518125,
      "total": 8.3
    },
    {
      "id": "M08",
      "pulse": 3.418897049307347,
      "change": 0.7020072243220816,
      "active": 2.81625,
      "total": 6.94
    },
    {
      "id": "M09",
      "pulse": 2.9118072788794875,
      "change": 0.3006601629762522,
      "active": 2.98125,
      "total": 6.19
    },
    {
      "id": "M10",
      "pulse": 3.5149218055791365,
      "change": 0.38503238175242216,
      "active": 2.9943750000000002,
      "total": 6.89
    },
    {
      "id": "M11",
      "pulse": 3.640088951739345,
      "change": 0.5982369592166243,
      "active": 2.510625,
      "total": 6.75
    },
    {
      "id": "M12",
      "pulse": 3.4146394917226743,
      "change": 0.3217287710025792,
      "active": 2.9925,
      "total": 6.73
    },
    {
      "id": "X01",
      "pulse": 0.6743878371070783,
      "change": 3.0,
      "active": 2.5612500000000002,
      "total": 6.24
    },
    {
      "id": "X02",
      "pulse": 1.613269545811944,
      "change": 3.0,
      "active": 2.9175,
      "total": 7.53
    },
    {
      "id": "X03",
      "pulse": 0.5630958598730212,
      "change": 1.451879572055142,
      "active": 2.9625000000000004,
      "total": 4.98
    },
    {
      "id": "X04",
      "pulse": 0.7970066743950625,
      "change": 3.0,
      "active": 2.8575,
      "total": 6.65
    },
    {
      "id": "X05",
      "pulse": 3.08653955149198,
      "change": 1.0812905394193646,
      "active": 2.9943750000000002,
      "total": 7.16
    },
    {
      "id": "X06",
      "pulse": 0.27924349115725655,
      "change": 1.2989301622315994,
      "active": 2.9025,
      "total": 4.48
    }
  ]
}
```

## listen-sealed.json

SHA-256  21cd28db15f619a84d0a7ed9120e4d628c36e9edfc2626e37bf0980c7b5dbc77

아래 JSON의 마지막 줄바꿈을 제외한 UTF-8 바이트 기준이다.

```json
{
  "salt": "d6cc093bb20405bed863106d93092dff",
  "criteria": "Blind listening only. X: distinctive texture, internal development, desire to replay. M: groove, arrangement, suitability for fashion film. Score each out of 10 overall. No DSP fallback.",
  "order": {
    "X": [
      "X02",
      "X01",
      "X04",
      "X03",
      "X05",
      "X06"
    ],
    "M": [
      "M01",
      "M06",
      "M12",
      "M07",
      "M10",
      "M04",
      "M03",
      "M08",
      "M09",
      "M02",
      "M05",
      "M11"
    ]
  },
  "ratings": {
    "X02": [
      8,
      "금속성 딸랑임부터 휘어지는 전자음과 저음까지 전환이 재치 있다. 다소 붐빈다."
    ],
    "X01": [
      7,
      "공간에 띄운 맑은 음과 저역의 충격이 대비된다. 끝 여백이 길다."
    ],
    "X04": [
      9,
      "미세한 마찰과 끊기는 소리가 선율로 번지고 크게 가라앉는 흐름이 인상적이다."
    ],
    "X03": [
      6,
      "낮게 울리는 공간과 드문 마찰음이 긴장을 유지하지만 후반 이음이 튄다."
    ],
    "X05": [
      7,
      "묵직한 박과 위에서 휘는 밝은 신스가 선명하다. 반복 이후 변화가 아쉽다."
    ],
    "X06": [
      8,
      "작은 물체의 굴러가는 질감과 뒤의 통 울림이 리듬처럼 이어진다."
    ],
    "M01": [
      8,
      "낮게 흐르는 플럭 위로 잘게 갈라지는 후반 레이어가 매력적이다."
    ],
    "M06": [
      5,
      "스냅과 두 음의 여백은 뚜렷하나 전개가 적다."
    ],
    "M12": [
      7,
      "빠른 플럭의 굴곡과 짧은 타격이 잘 맞고 반복이 다소 일찍 읽힌다."
    ],
    "M07": [
      6,
      "직선적인 드럼에서 중반에 소리가 들어오는 시점이 좋지만 도입부가 길다."
    ],
    "M10": [
      7,
      "둥근 두드림과 고음의 교대가 가볍고 안정적이다."
    ],
    "M04": [
      9,
      "낮은 저음에서 시작해 섬세한 음들이 점차 촘촘해지며 화면 전환을 이끌 것 같다."
    ],
    "M03": [
      8,
      "각진 플럭과 클랩의 대비가 강하고 마지막 잔향이 장면을 닫아준다."
    ],
    "M08": [
      6,
      "절제된 드럼에 뒤늦게 낮은 선율이 붙는다. 전반부가 단조롭다."
    ],
    "M09": [
      7,
      "부드러운 반복 위의 선명한 스네어가 안정적이나 후반 변화가 작다."
    ],
    "M02": [
      8,
      "짧은 선율과 비워둔 박의 대비가 경쾌하고 편집 지점이 뚜렷하다."
    ],
    "M05": [
      5,
      "앞에 튀는 높은 음과 강한 타격이 기억에 남지만 금세 피로하다."
    ],
    "M11": [
      8,
      "물방울 같은 플럭과 드문 날카로운 타격의 원근감이 좋다."
    ]
  }
}
```
