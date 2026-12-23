cd /home/claude/jj
export PYTHONHASHSEED=0
for x in fisika:XI fisika:XII kimia:XI kimia:XII ekonomi:XI ekonomi:XII sosiologi:XI sosiologi:XII geografi:XI geografi:XII informatika:XI informatika:XII kka:XI kka:XII biologi:XI biologi:XII prakarya:XI prakarya:XII pendais:XI pendais:XII matematika:XI matematika:XII sejarah:XI sejarah:XII pkn:XI pkn:XII bahasa-indonesia:XI bahasa-indonesia:XII pjok:XI pjok:XII bahasa-inggris:XI bahasa-inggris:XII; do
 echo "== $x"; python3 jj_gen.py ${x%:*} ${x#*:} 2>&1 | tail -4 | grep -v "^ok\|RPM diganti"; done
python3 guru.py  # nama guru sertifikat per kelas
python3 lab.py  # Lab Maya Fase F
