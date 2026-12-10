#!/bin/bash
cd /home/claude/randomania-videos/story20
for n in s02_ipek s03_saat1883 s04_iskenderiye s05_cakarta s06_ordek s07_kare_bayrak s08_olu_deniz s09_roma_yol s10_ubih s11_tristan s12_kagit_para s13_takimyildiz s14_tambora s15_nil s16_hindistan_saat s17_atlantis s18_sinir s19_mors s20_yesil_duvar; do
  [ -f ../narr20/$n.mp4 ] && continue
  ./run_one.sh $n >> logs/all.log 2>&1
done
echo ALLDONE >> logs/all.log
