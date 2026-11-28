# project name
name MOSFET
# execution graph
job 1   -post { extract_vars "$nodedir" n1_dvs.out 1 }  -o n1_dvs "sde -e -l n1_dvs.cmd"
job 551 -d "1"  -post { extract_vars "$nodedir" n551_des.out 551 }  -o n551_des "sdevice pp551_des.cmd"
job 2 -d "1"  -post { extract_vars "$nodedir" n2_des.out 2 }  -o n2_des "sdevice pp2_des.cmd"
job 503 -d "1"  -post { extract_vars "$nodedir" n503_des.out 503 }  -o n503_des "sdevice pp503_des.cmd"
job 587 -d "1"  -post { extract_vars "$nodedir" n587_des.out 587 }  -o n587_des "sdevice pp587_des.cmd"
job 563 -d "1"  -post { extract_vars "$nodedir" n563_des.out 563 }  -o n563_des "sdevice pp563_des.cmd"
job 575 -d "1"  -post { extract_vars "$nodedir" n575_des.out 575 }  -o n575_des "sdevice pp575_des.cmd"
job 4 -d "1"  -post { extract_vars "$nodedir" n4_des.out 4 }  -o n4_des "sdevice pp4_des.cmd"
job 6 -d "1"  -post { extract_vars "$nodedir" n6_des.out 6 }  -o n6_des "sdevice pp6_des.cmd"
job 7 -d "1"  -post { extract_vars "$nodedir" n7_des.out 7 }  -o n7_des "sdevice pp7_des.cmd"
job 8 -d "1"  -post { extract_vars "$nodedir" n8_des.out 8 }  -o n8_des "sdevice pp8_des.cmd"
job 9 -d "1"  -post { extract_vars "$nodedir" n9_des.out 9 }  -o n9_des "sdevice pp9_des.cmd"
job 10 -d "1"  -post { extract_vars "$nodedir" n10_des.out 10 }  -o n10_des "sdevice pp10_des.cmd"
job 47 -d "1"  -post { extract_vars "$nodedir" n47_des.out 47 }  -o n47_des "sdevice pp47_des.cmd"
job 53 -d "1"  -post { extract_vars "$nodedir" n53_des.out 53 }  -o n53_des "sdevice pp53_des.cmd"
job 59 -d "1"  -post { extract_vars "$nodedir" n59_des.out 59 }  -o n59_des "sdevice pp59_des.cmd"
job 65 -d "1"  -post { extract_vars "$nodedir" n65_des.out 65 }  -o n65_des "sdevice pp65_des.cmd"
job 71 -d "1"  -post { extract_vars "$nodedir" n71_des.out 71 }  -o n71_des "sdevice pp71_des.cmd"
job 77 -d "1"  -post { extract_vars "$nodedir" n77_des.out 77 }  -o n77_des "sdevice pp77_des.cmd"
job 11 -d "1"  -post { extract_vars "$nodedir" n11_des.out 11 }  -o n11_des "sdevice pp11_des.cmd"
job 23 -d "1"  -post { extract_vars "$nodedir" n23_des.out 23 }  -o n23_des "sdevice pp23_des.cmd"
job 29 -d "1"  -post { extract_vars "$nodedir" n29_des.out 29 }  -o n29_des "sdevice pp29_des.cmd"
job 35 -d "1"  -post { extract_vars "$nodedir" n35_des.out 35 }  -o n35_des "sdevice pp35_des.cmd"
job 12 -d "1"  -post { extract_vars "$nodedir" n12_des.out 12 }  -o n12_des "sdevice pp12_des.cmd"
job 13 -d "1"  -post { extract_vars "$nodedir" n13_des.out 13 }  -o n13_des "sdevice pp13_des.cmd"
job 14 -d "1"  -post { extract_vars "$nodedir" n14_des.out 14 }  -o n14_des "sdevice pp14_des.cmd"
job 15 -d "1"  -post { extract_vars "$nodedir" n15_des.out 15 }  -o n15_des "sdevice pp15_des.cmd"
job 3 -d "1"  -post { extract_vars "$nodedir" n3_des.out 3 }  -o n3_des "sdevice pp3_des.cmd"
job 5 -d "1"  -post { extract_vars "$nodedir" n5_des.out 5 }  -o n5_des "sdevice pp5_des.cmd"
check MOSFET_dvs.cmd 1788772667
check Equilibrium_des.cmd 1788505044
check sdevice.par 1787567636
check idvg_des.cmd 1788494069
check Id_Vd_des.cmd 1788503027
check global_tooldb 1697803711
check gtree.dat 1788772624
check ./Nitride.par 1698676163
check ./PolySilicon.par 1697803594
check ./SiO2.par 1697803594
check ./Silicide.par 1698676163
check ./Silicon.par 1697803594
check idvd_des.cmd 1788179017
# included files
file sdevice.par included ./Nitride.par
file sdevice.par included ./PolySilicon.par
file sdevice.par included ./SiO2.par
file sdevice.par included ./Silicide.par
file sdevice.par included ./Silicon.par
