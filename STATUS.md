# STATUS — AgentQuest V2 (agentquest-growth-v2)

## Entry (final)
> Let two users pair up so both earn a shared bonus badge mint only when both check in the same day, turning each check-in into a nudge that pulls a partner back daily.

- Length: 166 characters / 166 bytes, 1 sentence, UTF-8.
- sha256(entry.txt): `01a520e02f31d46a280377b84f9cb5cab11822f31b379199bc29ce92d191639d` (identical across 2 runs).

## Mechanism family
Duo/paired check-in with a shared bonus mint. V1 family was "streak-gated
limited mint" — V2 uses NO scarcity and NO streak gate: the reward is earned
jointly, every day, by two partners showing up together.

## Local scores per dimension (Strict Judge, RULES criteria 1–5, 0–5 each)
Winner #9 (Hcnsec glm-5.3-flash, duo-bonus): C1=5 C2=5 C3=5 C4=5 C5=5, total 25/25.

## Best-of-15 results (Strict Judge totals /25)
| # | Source | Family | Total |
|---|---|---|---|
| 9 | Hcnsec | duo-bonus | 25 |
| 11 | Hcnsec | crafting-screen | 24 |
| 12 | Hcnsec | invite-link | 24 |
| 14 | Builder | set-completion | 24 |
| 4 | CrowLLM | referral-badge | 23 |
| 1 | CrowLLM | duo | 23 |
| 10 | Hcnsec | rescue-token | 22 |
| 2 | CrowLLM | rescue-token | 21 |
| 5 | OpenRouter | badge-combo | 21 |
| 8 | OpenRouter | gift-mint | 21 |
| 13 | Builder | profile-showcase | 21 |
| 7 | OpenRouter | leaderboard-tile | 20 |
| 15 | Builder | streak-nudge | 20 |
| 6 | OpenRouter | tiered-quest | 17 |
| 3 | CrowLLM | checkin-chain | 16 |

Top 5 pairwise (blind, RULES order): #9 4–0, #12 3–1, #14 2–2, #4 1–3, #11 0–4.
Winner: #9, unanimous.

## Gate pola 3/3 (winner-patterns)
- (a) Objek spesifik: shared bonus badge mint, pair of users — YA.
- (b) Langkah konkret: pair up; both check in the same day — YA.
- (c) Mekanisme sebab-akibat: each check-in nudges the partner back daily — YA.

## Novelty check (adaptasi — tidak ada comp tertutup sekeluarga)
- Web search frasa kunci ("pair up" + "shared bonus badge" + AgentQuest): 0 kemunculan.
- Board R1 yang terlihat (11 judul di sekitar rank 3171): tidak ada yang memuat elemen kunci kalimat ini ("pair up", "shared bonus badge mint only when both check in the same day", "nudge that pulls a partner back"). Satu judul "Duo Badge" (rank 3176) menunjukkan topik duo ada di field, tapi judul adalah label, bukan teks yang dinilai; mekanisme kalimat ini (bonus mint bersama hanya bila keduanya check-in di hari yang sama + nudge timbal-balik) berbeda dari label itu.
- Keterbatasan jujur: board penuh tersembunyi selama blind rounds, jadi ≥100 teks live tidak bisa di-fetch; pengecekan dilakukan atas yang bisa diakses (11 judul board + pencarian web).

## Advisor pool notes
- CrowLLM: minimax + qwen3.8 503 model_not_found (tidak melayani); glm-5.3-flash:free OK (4 kandidat).
- OpenRouter: flint-v1.1 404, default flint-v1.0:free 404 (tidak tersedia lagi); gpt-4o-mini OK (4 kandidat).
- Hcnsec: glm-5.3-flash percobaan pertama habis token di reasoning (finish_reason=length, tanpa teks); retry prompt singkat + max-tokens 8192 OK (4 kandidat).
- Builder-authored: 3 kandidat (#13–#15). Advisor = pool saja, bukan entri langsung.

## V1 (for reference only — repo/dir V1 TIDAK dibaca)
- V1 submission 01a25477: R1 rank 3171/3731, score 404780. V2 counts from R2 (cutoff 13:49:50 WIB 10 Des 2026). Target: R2 top-500 (final-heat cut).
