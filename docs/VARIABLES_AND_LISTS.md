# Variables and lists

In `.scr` files, backticked names are scalar variables and `@name` is a list. Where one target owns multiple variables with the **same name** (or a local variable shares a name with a Stage global), the label gets an `[id:xxxxxxxx]` suffix derived from the real variable ID so distinct variables never blur together.

## Global (Stage) variables

| Name | Initial value | Cloud | Reference sites | Full ID |
|---|---|---|---:|---|
| `Delay` | `4.8` | no | 1 | `UW~;foM#T00j331d2P5.` |
| `Icon taken?` | `"0"` | no | 3 | `^o=vD@u]K%M{5),Fo_!a` |
| `Polo number` | `"7"` | no | 1 | `whUqM~$[{O)4o(|Ju8^9` |
| `Character` | `"09"` | no | 1 | `on!Fn^rV8;K`2(3fS}J-` |
| `X` | `130` | no | 1 | `%1D4|MW;cKlU!5[?F~_A` |
| `Y` | `-97` | no | 1 | `0*|k-9~?nfBfTHFoXF@e` |
| `Putted characters` | `7` | no | 1 | `yH$jhO#zrB^EALSeHPM+` |
| `Auto mode` | `"0"` | no | 1 | `P_pY{f%2_YUWm}hhsCh%` |
| `Dark mode` | `"1"` | no | 2 | `~ww2vou4n-q4CvB2FCsY` |
| `Restart code` | `0` | no | 0 | `@p6Gs5Kq]vz/p8FIH^mr` |
| `Symbol number` | `"0"` | no | 0 | ``jEk@4|i[#Fk?(8x)AV.-my variable` |
| `Accent color` | `"0"` | no | 2 | `LUC)0bY8W~thnv2ds,*V` |
| `Random Polo` | `16` | no | 2 | `mwCt^$,P+K~pTCCZ|VKl` |
| `Random character` | `19` | no | 2 | `6C_zd.A=T]p{`;,u*jrA` |
| `Window` | `"0"` | no | 7 | `*y9fjZnRW+KyM}=VUVK-` |
| `MouseY` | `180` | no | 0 | `dfk|JZOnhX1|;B=PF]39` |
| `Remove Polo` | `"1"` | no | 2 | `~+^VY]NkB1LTTk#1T_Ii` |
| `Polo ded lol` | `"1"` | no | 20 | `W;gk}+5*^CdPA@m%Hky4` |
| `is removed polo active?` | `"1"` | no | 2 | `rVr+-_zCb/`p+M-8Ii})` |
| `Freeze Muted Polos?` | `"1"` | no | 1 | `r@4Q#Z.#s4+ffZLv_SIK` |
| `phase` | `"1"` | no | 2 | `S,?j6u%g[aITivaNIVAy` |
| `gallery page` | `"1"` | no | 7 | `I$p=^^(,##TkyO#:4(|v` |
| `max gallery` | `22` | no | 1 | `tVFp9gKhx,)S2TT!HZr(` |
| `gallery phase2 page` | `10` | no | 1 | `{O`T]0}PY,|?ShRW}l_}` |

## Global (Stage) lists

| Name | Initial length | Initial items (preview) | Reference sites | Full list ID |
|---|---:|---|---:|---|
| `Characters` | 20 | `["1", "1", "1", "0", "0", "1", "1", "1", "1", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"]` | 116 | `j9R~|FP%-)0.b_ZqX1+*` |
| `Polos` | 7 | `["1", "1", "1", "1", "1", "1", "1"]` | 30 | `If`q7--T^C)-E6Ngo]V^` |
| `Enabled List` | 7 | `["1", "1", "1", "1", "1", "1", "1"]` | 108 | `otV.lpFDROzle:X0p7@2` |
| `Set of Buttons Enable List` | 7 | `["0", "0", "0", "0", "0", "0", "0"]` | 7 | `OG#u2GM!{9l[BJZH#VCh` |
| `test` | 0 | `[]` | 0 | `GFw^|3tHJ7e6]#e!#xmw` |

## Sprite-local variables by target

Each sprite has its **own independent instance** of a local variable (for example, every `Polo` sprite has its own `Animation playing`, and every character sprite has its own `MuteEnable`/`Polo Im On RN`/`Graphics`).

| Target | Local var count | Rendered labels in this target's `.scr` files |
|---|---:|---|
| [Orange (Oren)](../src/01-Orange_Oren/README.md#variables) | 3 | `` `Graphics` ``, `` `Polo Im On RN` ``, `` `MuteEnable` `` |
| [Red (Raddy)](../src/02-Red_Raddy/README.md#variables) | 9 | `` `Graphics`[id:db3Kn12G] ``, `` `Polo Im On RN`[id:XsmRz6zE] ``, `` `MuteEnable`[id:85kIRnHZ] ``, `` `Graphics`[id:wOF3kiLF] ``, `` `Polo Im On RN`[id:ygT1HrYK] ``, `` `MuteEnable`[id:kfNIzUbP] ``, `` `Graphics`[id:UIKcIGt8] ``, `` `Polo Im On RN`[id:jowX5Ybo] ``, `` `MuteEnable`[id:is1H06DQ] `` |
| [Silver (Clukr)](../src/03-Silver_Clukr/README.md#variables) | 6 | `` `Graphics`[id:wOF3kiLF] ``, `` `Polo Im On RN`[id:ygT1HrYK] ``, `` `MuteEnable`[id:kfNIzUbP] ``, `` `Graphics`[id:db3Kn12G] ``, `` `Polo Im On RN`[id:XsmRz6zE] ``, `` `MuteEnable`[id:85kIRnHZ] `` |
| [Fun Bot](../src/04-Fun_Bot/README.md#variables) | 6 | `` `Graphics`[id:KuoF00XU] ``, `` `Polo Im On RN`[id:X8SBNnMZ] ``, `` `MuteEnable`[id:2IqwjGte] ``, `` `Graphics`[id:wOF3kiLF] ``, `` `Polo Im On RN`[id:ygT1HrYK] ``, `` `MuteEnable`[id:kfNIzUbP] `` |
| [Green (Vineria)](../src/05-Green_Vineria/README.md#variables) | 6 | `` `Graphics`[id:gtCfxz7H] ``, `` `Polo Im On RN`[id:urlreyKr] ``, `` `MuteEnable`[id:HgghjUWd] ``, `` `Graphics`[id:KuoF00XU] ``, `` `Polo Im On RN`[id:X8SBNnMZ] ``, `` `MuteEnable`[id:2IqwjGte] `` |
| [Gray (Gray)](../src/06-Gray_Gray/README.md#variables) | 3 | `` `Graphics` ``, `` `Polo Im On RN` ``, `` `MuteEnable` `` |
| [Brown (brud)](../src/07-Brown_brud/README.md#variables) | 6 | `` `Graphics`[id:ojkVb8Uz] ``, `` `Polo Im On RN`[id:9YD7LgA4] ``, `` `MuteEnable`[id:pnoH8keh] ``, `` `Graphics`[id:7hFICwfu] ``, `` `Polo Im On RN`[id:3iClZbtH] ``, `` `MuteEnable`[id:UlSbTYTn] `` |
| [Gold (Garnold)](../src/08-Gold_Garnold/README.md#variables) | 6 | `` `Graphics`[id:gXXPeS5V] ``, `` `Polo Im On RN`[id:OCOFFrF7] ``, `` `MuteEnable`[id:D6wZBCNY] ``, `` `Graphics`[id:ojkVb8Uz] ``, `` `Polo Im On RN`[id:9YD7LgA4] ``, `` `MuteEnable`[id:pnoH8keh] `` |
| [Lime (OWAKCX)](../src/09-Lime_OWAKCX/README.md#variables) | 3 | `` `Graphics` ``, `` `Polo Im On RN` ``, `` `MuteEnable` `` |
| [Sky blue (Sky)](../src/10-Sky_blue_Sky/README.md#variables) | 21 | `` `Graphics`[id:QBBJS6kK] ``, `` `Polo Im On RN`[id:UHCiIIvJ] ``, `` `MuteEnable`[id:6omj0nwP] ``, `` `Graphics`[id:KuoF00XU] ``, `` `Polo Im On RN`[id:X8SBNnMZ] ``, `` `MuteEnable`[id:2IqwjGte] ``, `` `Graphics`[id:gtCfxz7H] ``, `` `Polo Im On RN`[id:urlreyKr] ``, `` `MuteEnable`[id:HgghjUWd] ``, `` `Graphics`[id:7hFICwfu] ``, `` `Polo Im On RN`[id:3iClZbtH] ``, `` `MuteEnable`[id:UlSbTYTn] ``, `` `Graphics`[id:ojkVb8Uz] ``, `` `Polo Im On RN`[id:9YD7LgA4] ``, `` `MuteEnable`[id:pnoH8keh] ``, `` `Graphics`[id:gXXPeS5V] ``, `` `Polo Im On RN`[id:OCOFFrF7] ``, `` `MuteEnable`[id:D6wZBCNY] ``, `` `Graphics`[id:iIGNe8sX] ``, `` `Polo Im On RN`[id:9JikYVLg] ``, `` `MuteEnable`[id:k9ClWCnI] `` |
| [Mr. Sun](../src/11-Mr._Sun/README.md#variables) | 3 | `` `Graphics` ``, `` `Polo Im On RN` ``, `` `MuteEnable` `` |
| [Purple (Durple)](../src/12-Purple_Durple/README.md#variables) | 16 | `` `Graphics`[id:5oOPFqSV] ``, `` `Polo Im On RN`[id:wQIwIwX0] ``, `` `MuteEnable`[id:CrrKy2k4] ``, `` `Graphics`[id:7hFICwfu] ``, `` `Polo Im On RN`[id:3iClZbtH] ``, `` `MuteEnable`[id:UlSbTYTn] ``, `` `Graphics`[id:0RsU7qxd] ``, `` `Polo Im On RN`[id:s287krDj] ``, `` `MuteEnable`[id:FQ3lZ0tN] ``, `` `Graphics`[id:LTPPWA5P] ``, `` `Polo Im On RN`[id:0s3eXBxF] ``, `` `MuteEnable`[id:00xwBfpY] ``, `` `Graphics`[id:eaoEkJ3F] ``, `` `Polo Im On RN`[id:weDzuZch] ``, `` `MuteEnable`[id:SNtezWau] ``, `` `Place taken` `` |
| [Mr. Tree](../src/13-Mr._Tree/README.md#variables) | 3 | `` `Graphics` ``, `` `Polo Im On RN` ``, `` `MuteEnable` `` |
| [Yellow (Simon)](../src/14-Yellow_Simon/README.md#variables) | 3 | `` `Graphics` ``, `` `Polo Im On RN` ``, `` `MuteEnable` `` |
| [Tan (Tunner)](../src/15-Tan_Tunner/README.md#variables) | 3 | `` `Graphics` ``, `` `Polo Im On RN` ``, `` `MuteEnable` `` |
| [Mr. Fun Computer](../src/16-Mr._Fun_Computer/README.md#variables) | 3 | `` `Graphics` ``, `` `Polo Im On RN` ``, `` `MuteEnable` `` |
| [White (Wenda)](../src/17-White_Wenda/README.md#variables) | 22 | `` `Graphics`[id:eaoEkJ3F] ``, `` `Polo Im On RN`[id:weDzuZch] ``, `` `MuteEnable`[id:SNtezWau] ``, `` `Place taken` ``, `` `Graphics`[id:LTPPWA5P] ``, `` `Polo Im On RN`[id:0s3eXBxF] ``, `` `MuteEnable`[id:00xwBfpY] ``, `` `Graphics`[id:5oOPFqSV] ``, `` `Polo Im On RN`[id:wQIwIwX0] ``, `` `MuteEnable`[id:CrrKy2k4] ``, `` `Graphics`[id:0RsU7qxd] ``, `` `Polo Im On RN`[id:s287krDj] ``, `` `MuteEnable`[id:FQ3lZ0tN] ``, `` `Graphics`[id:5USD7soq] ``, `` `Polo Im On RN`[id:ctjyyBb0] ``, `` `MuteEnable`[id:urnjv9WM] ``, `` `Graphics`[id:9FAu4HFA] ``, `` `Polo Im On RN`[id:ch3jIAYH] ``, `` `MuteEnable`[id:vwFY3zox] ``, `` `Graphics`[id:Qlyt7YqZ] ``, `` `Polo Im On RN`[id:KKQM2lOf] ``, `` `MuteEnable`[id:4SVzPYpo] `` |
| [Pink (Pinki)](../src/18-Pink_Pinki/README.md#variables) | 3 | `` `Graphics` ``, `` `Polo Im On RN` ``, `` `MuteEnable` `` |
| [Blue (Jevin)](../src/19-Blue_Jevin/README.md#variables) | 9 | `` `Graphics`[id:ZYqZqV7y] ``, `` `Polo Im On RN`[id:HVkhUnUC] ``, `` `MuteEnable`[id:KAc6v3EN] ``, `` `Graphics`[id:c69Gd9AH] ``, `` `Polo Im On RN`[id:iYx9akvV] ``, `` `MuteEnable`[id:nBAWE9N7] ``, `` `Graphics`[id:1KJ3L1fh] ``, `` `Polo Im On RN`[id:wrgAmcWs] ``, `` `MuteEnable`[id:eoImFL1T] `` |
| [Black?](../src/20-Black/README.md#variables) | 3 | `` `Graphics` ``, `` `Polo Im On RN` ``, `` `MuteEnable` `` |
| [Icons](../src/22-Icons/README.md#variables) | 2 | `` `Place taken` ``, `` `temp` `` |
| [More button](../src/26-More_button/README.md#variables) | 1 | `` `Graphics` `` |
| [Polo 1](../src/31-Polo_1/README.md#variables) | 3 | `` `Random` ``, `` `Is active?` ``, `` `Animation playing` `` |
| [Polo 2](../src/32-Polo_2/README.md#variables) | 3 | `` `Random` ``, `` `Is active?` ``, `` `Animation playing` `` |
| [Polo 3](../src/33-Polo_3/README.md#variables) | 3 | `` `Random` ``, `` `Is active?` ``, `` `Animation playing` `` |
| [Polo 4](../src/34-Polo_4/README.md#variables) | 3 | `` `Random` ``, `` `Is active?` ``, `` `Animation playing` `` |
| [Polo 5](../src/35-Polo_5/README.md#variables) | 3 | `` `Random` ``, `` `Is active?` ``, `` `Animation playing` `` |
| [Polo 6](../src/36-Polo_6/README.md#variables) | 3 | `` `Random` ``, `` `Is active?` ``, `` `Animation playing` `` |
| [Polo 7](../src/37-Polo_7/README.md#variables) | 3 | `` `Random` ``, `` `Is active?` ``, `` `Animation playing` `` |
| [Mute Buttons](../src/38-Mute_Buttons/README.md#variables) | 1 | `` `Buttons Numba` `` |
| [loop controller](../src/39-loop_controller/README.md#variables) | 1 | `` `Buttons Numba` `` |
| [gallery button](../src/44-gallery_button/README.md#variables) | 1 | `` `Graphics` `` |
| [gallery screen + button](../src/45-gallery_screen_button/README.md#variables) | 2 | `` `clone id` ``, `` `allow key?` `` |

## Sprite-local lists

All lists in this project live on the **Stage** (global scope); no sprite owns a list.
