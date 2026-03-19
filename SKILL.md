---
name: rocky-threads-daily
description: 매일 오후 5시(KST) 디지털 노마드 및 여행 꿀팁을 Threads에 자동 포스팅합니다. 100% 사실 기반의 유용한 정보를 공유합니다.
---

# Rocky Threads Daily

이 스킬은 매일 오후 5시에 Threads에 유용한 디지털 노마드/여행 꿀팁을 포스팅하기 위해 사용합니다.

## 포스팅 규칙
1. **사실 기반**: 공식적인 정보나 정부기관 링크를 반드시 포함하세요.
2. **Humanize**: AI가 쓴 느낌이 나지 않도록 자연스러운 문체로 작성하세요.
3. **가이드라인**: 디지털 노마드 비자, 생활 꿀팁, 세금 정보 등 여행자에게 실질적으로 도움이 되는 주제를 선정합니다.

## 자동 실행
`HEARTBEAT.md`를 통해 매일 오후 5시 전후로 스크립트가 호출되도록 설정되어 있습니다.

## 스크립트 사용
- `scripts/post_daily.py`: 실제 Threads 포스팅을 수행하는 스크립트입니다.
- 환경 변수 `THREADS_ACCESS_TOKEN_ROSIE_NOMAD`와 `THREADS_USER_ID_ROSIE_NOMAD`가 필요합니다.
