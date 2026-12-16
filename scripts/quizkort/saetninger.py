# subjekt | verbum | resten     (u = du, "Wewe" = du med wewe foran, ellers navn(e))
TA = """
u|nunua|ndizi sokoni kesho
Mama|nunua|samaki sokoni kesho asubuhi
u|nunua|zawadi dukani
Kaka|nunua|pikipiki mpya mwezi wa kumi
Ole na Ib|nunua|maji baridi dukani
Bibi|nunua|sabuni dukani kesho
u|soma|Kiswahili kesho
Watoto|soma|shuleni kesho
Trine|soma|kitabu leo jioni
Kaka na dada|soma|vitabu nyumbani baadaye
Wewe|soma|Jumatatu
u|imba|kanisani Jumapili
Watoto|imba|shuleni kesho asubuhi
Bibi|imba|kanisani kesho
u|imba|wimbo shuleni kesho
u|cheza|mpira kesho jioni
Mtoto|cheza|nyumbani baadaye
Ole na Ib|cheza|mpira shuleni Jumamosi
Juma|cheza|ngoma kesho jioni
Watoto|cheza|ngoma kijijini Jumamosi
u|rudi|nyumbani saa kumi
Baba|rudi|kesho jioni
Ole na Ib|rudi|Denimarka mwezi wa nane
Wewe|rudi|shuleni baadaye
Dada|rudi|Bukoba Jumapili
Amina|rudi|kijijini mwezi wa sita
u|kaa|nyumbani kesho
Mama na baba|kaa|Zanzibar mwezi wa saba
Trine|kaa|Moshi kesho
u|kaa|Bagamoyo Jumamosi na Jumapili
Vijana|kaa|mjini leo jioni
u|lala|nyumbani leo usiku
Watoto|lala|saa tatu usiku
Bibi|lala|baadaye
Wewe|lala|saa nne usiku
u|fika|Bukoba kesho
Mwalimu|fika|shuleni saa mbili
Ole na Ib|fika|Zanzibar Jumamosi
Mama|fika|Moshi na basi
u|ondoka|kesho asubuhi
Kaka|ondoka|saa moja asubuhi
Wazee|ondoka|baadaye
Ole|ondoka|Tanzania mwezi wa nane
u|uza|maembe sokoni kesho
Mama|uza|ndizi sokoni Jumamosi
Vijana|uza|pipi shuleni kesho
Juma|uza|samaki sokoni kesho asubuhi
u|uza|baisikeli
u|toka|nyumbani saa mbili
Baba|toka|kanisani saa sita
Watoto|toka|shuleni saa kumi
Dada|toka|dukani baadaye
u|omba|lifti kesho
Ole|omba|chai na maandazi baadaye
Mama na baba|omba|chumba safi
u|omba|chapati mbili
Watoto|omba|pipi
u|penda|Zanzibar
Watoto|penda|zawadi
u|taka|chai baadaye
Dada|taka|soda baridi baadaye
u|la|chapati kesho asubuhi
Mama|la|samaki leo jioni
Watoto|la|wali na kuku shuleni
Wewe|la|nyumbani leo jioni
Ole na Ib|la|ugali sokoni baadaye
Bibi|la|ndizi kesho
u|la|maandazi saa mbili asubuhi
Kaka na dada|la|chipsi mjini Jumamosi
u|la|pilau Jumapili
Mtoto|la|matunda baadaye
u|nywa|chai kesho asubuhi
Baba|nywa|bia baadaye
Watoto|nywa|maziwa shuleni
Wewe|nywa|maji baridi
Mama na baba|nywa|chai saa kumi
Trine|nywa|juici ya embe
u|nywa|soda baridi baadaye
Simba|nywa|soda kanisani
u|ja|shuleni kesho
Mwalimu|ja|saa tatu
Wazee|ja|kanisani Jumapili
Wewe|ja|nyumbani leo jioni
Dada|ja|Bukoba mwezi wa tisa
Ole na Ib|ja|kesho asubuhi
u|ja|sokoni na mama
Bibi|ja|Jumamosi
u|wa|nyumbani leo jioni
Watoto|wa|shuleni kesho
Mama|wa|sokoni kesho asubuhi
Wewe|wa|Zanzibar mwezi wa saba
Ole na Ib|wa|Denimarka Jumamosi
Baba|wa|kanisani Jumapili
u|wa|hapa saa mbili
Kaka na dada|wa|mjini baadaye
Mwalimu|wa|shuleni saa mbili
u|enda|sokoni kesho
Mama|enda|Moshi na basi
Watoto|enda|shuleni kwa mguu
Wewe|enda|mjini na bajaji
Ole|enda|Zanzibar na ndege
Vijana|enda|kanisani Jumapili
u|enda|dukani baadaye
Bibi|enda|kijijini mwezi wa sita
u|enda|Dar es Salaam na basi
Kaka na dada|enda|sokoni kwa mguu
u|fanya|kazi kesho
Baba|fanya|kazi sokoni Jumamosi
Mama na baba|fanya|kazi baadaye
Dada|fanya|kazi nyumbani leo jioni
Vijana|fanya|kazi kijijini
Wewe|fanya|kazi saa mbili
Juma|fanya|kazi mjini kesho
u|nunua|chai na sukari dukani
Watoto|nunua|pipi dukani
u|soma|kitabu kesho
Mtoto|imba|nyumbani leo jioni
u|cheza|ngoma Jumamosi
Kaka|rudi|kazini baadaye
Amina|kaa|nyumbani kesho
u|fika|nyumbani saa kumi na mbili
Watoto|ondoka|shuleni saa kumi
Bibi|uza|kanga sokoni
u|toka|kanisani saa sita
Mama|omba|maji baridi
u|la|samaki na wali
Watoto|nywa|soda baridi Jumamosi
Mama|ja|shuleni kesho
Wewe|wa|kazini kesho
Baba|enda|kazini kwa baisikeli? 
""".replace("kwa baisikeli? ","na baisikeli")

LI = """
u|penda|chakula
u|penda|Zanzibar
Mama|penda|zawadi
Watoto|penda|pipi
Wewe|penda|filamu?
u|taka|chai jana
Dada|taka|soda baridi
u|omba|lifti jana
Ole|omba|chai na maandazi
Mama na baba|omba|chumba safi
u|nunua|ndizi sokoni jana
Baba|nunua|samaki sokoni asubuhi
Kaka na dada|nunua|maji dukani
u|nunua|kanga juzi
Trine|nunua|pikipiki mpya
Wewe|nunua|zawadi
u|soma|jana jioni
Watoto|soma|shuleni jana
u|soma|kitabu juzi
Mwalimu|soma|Kiswahili
u|imba|kanisani Jumapili
Bibi|imba|kanisani jana
Watoto|imba|shuleni asubuhi
u|cheza|mpira jana
Mtoto|cheza|nyumbani asubuhi
Ole na Ib|cheza|ngoma juzi
Wewe|cheza|na watoto jana
u|rudi|nyumbani saa kumi
Mama|rudi|nyumbani jana jioni
Ole na Ib|rudi|Denimarka juzi
Amina|rudi|kijijini jana
u|kaa|nyumbani jana
Bibi|kaa|Bukoba juzi
Vijana|kaa|mjini jana jioni
u|lala|nyumbani jana usiku
Watoto|lala|saa mbili usiku
u|lala|vizuri?
u|fika|shuleni saa mbili
Mwalimu|fika|saa tatu asubuhi
Ole na Ib|fika|Zanzibar juzi
u|ondoka|asubuhi
Kaka|ondoka|Jumapili
u|uza|maembe sokoni
Mama|uza|ndizi jana
Juma|uza|samaki sokoni juzi
u|toka|kanisani saa sita
Watoto|toka|shuleni saa kumi
Dada|toka|dukani
u|omba|maji baridi
Bibi|nunua|sabuni dukani
u|imba|wimbo jana
u|cheza|ngoma Jumamosi
Baba|rudi|kazini asubuhi
Trine|kaa|Moshi juzi
Mama na baba|fika|Bukoba jana
Vijana|ondoka|jana jioni
u|la|chapati asubuhi
Mama|la|samaki jana jioni
Watoto|la|wali na kuku shuleni
Wewe|la|nyumbani jana
Ole na Ib|la|ugali sokoni
Bibi|la|ndizi asubuhi
u|la|maandazi jana
Kaka na dada|la|chipsi mjini juzi
Simba|la|chapati kanisani
u|nywa|chai asubuhi
Baba|nywa|bia jana jioni
Watoto|nywa|maziwa shuleni
Wewe|nywa|maji baridi
Mama na baba|nywa|chai saa kumi
Trine|nywa|juici ya embe
Mbuzi|nywa|soda
u|ja|shuleni jana
Mwalimu|ja|saa tatu
Wazee|ja|kanisani Jumapili
Wewe|ja|hapa jana jioni
Dada|ja|Bukoba juzi
Ole na Ib|ja|asubuhi
u|ja|sokoni na mama
u|wa|nyumbani jana jioni
Watoto|wa|shuleni jana
Mama|wa|sokoni asubuhi
Wewe|wa|Zanzibar mwezi wa saba
Ole na Ib|wa|Denimarka juzi
Baba|wa|kanisani Jumapili
u|wa|kazini jana
Kaka na dada|wa|mjini jana jioni
u|enda|sokoni jana
Mama|enda|Moshi na basi
Watoto|enda|shuleni kwa mguu
Wewe|enda|mjini na bajaji
Ole|enda|Zanzibar na ndege
Vijana|enda|kanisani Jumapili
u|enda|dukani asubuhi
Bibi|enda|kijijini juzi
u|fanya|kazi jana
Baba|fanya|kazi sokoni juzi
Mama na baba|fanya|kazi Jumamosi
Dada|fanya|kazi nyumbani jana jioni
Vijana|fanya|kazi kijijini
u|fanya|kazi asubuhi
Juma|fanya|kazi mjini jana
u|nywa|soda baridi jana
Mama|ja|shuleni jana
Watoto|enda|dukani kwa mguu
""".replace("Wewe|penda|filamu?\n","Wewe|penda|wali na samaki\n").replace("u|lala|vizuri?\n","Mtoto|lala|nyumbani jana usiku\n")

NA = """
u|penda|chai
u|penda|Zanzibar
Watoto|penda|pipi
Mama|penda|kanga
Wewe|penda|ugali
Kaka|penda|mpira
u|taka|chai sasa
Dada|taka|soda baridi
Watoto|taka|maji
u|taka|lifti
u|omba|chumba safi
Ole|omba|chai na maandazi
Mama na baba|omba|maji baridi
u|itwa|Juma
Mtoto|itwa|Amina
Wewe|itwa|Ole
u|ishi|Denimarka
Bibi|ishi|kijijini
Mama na baba|ishi|Bukoba
Wewe|ishi|Moshi
Mwalimu|ishi|mjini
u|nunua|ndizi sokoni
Baba|nunua|samaki sokoni leo
Kaka na dada|nunua|maji dukani
Wewe|nunua|kanga
u|soma|Kiswahili
Watoto|soma|shuleni leo
Trine|soma|kitabu sasa
Mwalimu|soma|nyumbani
u|imba|kanisani
Bibi|imba|sasa
Watoto|imba|shuleni
u|cheza|mpira leo
Mtoto|cheza|nyumbani sasa
Ole na Ib|cheza|ngoma
u|rudi|nyumbani sasa
Mama|rudi|sokoni
Ole na Ib|rudi|Denimarka leo
u|kaa|nyumbani leo
Bibi|kaa|Bukoba
Vijana|kaa|mjini
u|lala|sasa
Watoto|lala|saa mbili usiku
u|fika|shuleni saa mbili
Mwalimu|fika|sasa
u|ondoka|sasa
Kaka|ondoka|leo
u|uza|maembe sokoni
Mama|uza|ndizi
Juma|uza|samaki sokoni leo
u|toka|kanisani
Watoto|toka|shuleni sasa
Dada|toka|dukani
u|toka|Denimarka
Amina|toka|Bagamoyo
u|soma|kitabu leo
Ole na Ib|uza|pipi shuleni
u|la|chapati asubuhi
Mama|la|samaki leo
Watoto|la|wali na kuku shuleni
Wewe|la|nyumbani leo
Ole na Ib|la|ugali sokoni
Bibi|la|ndizi
u|la|maandazi sasa
Kaka na dada|la|chipsi mjini
Simba|la|nyama ya mbuzi
u|nywa|chai asubuhi
Baba|nywa|bia leo
Watoto|nywa|maziwa shuleni
Wewe|nywa|maji baridi
Mama na baba|nywa|chai sasa
Trine|nywa|juici ya embe
Simba|nywa|soda kanisani
u|nywa|kahawa?
u|ja|shuleni leo
Mwalimu|ja|sasa
Wazee|ja|kanisani leo
Wewe|ja|sokoni na mama
Dada|ja|Bukoba leo
Ole na Ib|ja|sasa
u|enda|sokoni leo
Mama|enda|Moshi na basi
Watoto|enda|shuleni kwa mguu
Wewe|enda|mjini na bajaji
Ole|enda|Zanzibar na ndege
Vijana|enda|kanisani leo
u|enda|dukani sasa
Bibi|enda|kijijini
u|enda|kazini na baisikeli
u|fanya|kazi leo
Baba|fanya|kazi sokoni
Mama na baba|fanya|kazi sasa
Dada|fanya|kazi nyumbani
Vijana|fanya|kazi kijijini
Wewe|fanya|kazi mjini
Juma|fanya|kazi sasa
u|nywa|soda baridi
Mama|ja|shuleni leo
Watoto|enda|dukani sasa
u|la|samaki na wali
Kaka|nywa|maji sasa
Mbuzi|la|nyumbani
""".replace("u|nywa|kahawa?\n","u|nywa|maji sasa\n")
TA += """
u|soma|na Trine kesho
Mama na baba|rudi|Bukoba Jumapili
u|nunua|bia mbili
Dada|lala|nyumbani kesho
u|ondoka|na basi saa moja
"""
LI += """
u|nunua|bia mbili jana
Dada|lala|saa nne usiku
u|ondoka|na basi saa moja
"""
NA += """
u|ishi|nyumbani na mama
Dada|nunua|sabuni dukani
u|imba|wimbo sasa
Mama na baba|kaa|Zanzibar
Watoto|rudi|nyumbani sasa
u|cheza|na watoto
"""
