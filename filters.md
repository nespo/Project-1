# Filter Design Table

Assumption: the tones are exactly 100 Hz apart, so we choose cutoffs between tones (150 Hz, 250 Hz, 350 Hz) or narrow BPF windows around a single tone.

| Frequency Component        | Filter Type     | Cutoff Frequency/Frequencies                                                   |
| -------------------------- | --------------- | ------------------------------------------------------------------------------ |
| 100 Hz                     | Low Pass (LPF)  | fc ≈ 150 Hz (passes 100 Hz, rejects ≥200 Hz)                                   |
| 400 Hz                     | High Pass (HPF) | fc ≈ 350 Hz (passes 400 Hz, rejects ≤300 Hz)                                   |
| 100 Hz and 200 Hz          | Low Pass (LPF)  | fc ≈ 250 Hz (passes 100 & 200 Hz, rejects ≥300 Hz)                             |
| 200 Hz                     | Band Pass (BPF) | fL ≈ 190 Hz, fH ≈ 210 Hz                                                       |
| 300 Hz                     | Band Pass (BPF) | fL ≈ 290 Hz, fH ≈ 310 Hz                                                       |
| 300 Hz and 400 Hz          | High Pass (HPF) | fc ≈ 250 Hz (passes 300 & 400 Hz, rejects 100 & 200 Hz)                        |
| 200 Hz and 300 Hz          | Band Pass (BPF) | fL ≈ 150 Hz, fH ≈ 350 Hz (passes 200 & 300 Hz, rejects 100 & 400 Hz)           |
| 200 Hz, 300 Hz, and 400 Hz | High Pass (HPF) | fc ≈ 150 Hz (rejects 100 Hz, passes 200–400 Hz)                                |
| 100 Hz and 400 Hz          | Band Stop (BSF) | stopband: fL ≈ 150 Hz, fH ≈ 350 Hz (rejects 200 & 300 Hz, passes 100 & 400 Hz) |
