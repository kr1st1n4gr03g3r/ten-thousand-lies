# Ten Thousand Lies

```
........                                            .^!?!~~~!!^.                                    
      .                                          .!5#@@@@@@@@@&BY~                                  
                                               :Y#@@@@@@@@@@@@@@&@Y                                 
                                              ~#@@@@@@@@@@&YJG@@P?#^                                
                                             ^B@@@@@@@@@@BP7~Y#@B~?^                                
                                             ^P&@@@@@@@@@5JYY5BYJ55.                                
                                       .^...~G@@@@@@@@@@@@G5YYP??JY.                                
    ...                              :!7JYG&@@@@@@@&&@@PJJYJPGYP5^                                  
  ....                            .^?JYYYPB@@@@@@@PJ55BP!~^^?5BP7 ..:!~^                            
 .....                         .^!775PJYY55G#@@@@G^:^!~~~^::^!Y7:^^5&@@@BJ:                         
 ......                     .^!JPPY?5&PY55GBB&@@@#J!!~!!^~~!!J!:.:Y@@@@@@@#!~^                      
 .......                  ^!!?P#BBB7Y&@GP5B@@&@@@#BG5PGBGG5P7^    5&@@@@@@&@@@#J^                   
........                ^!5GPG#@&B&?5&@GGPPG#@&&@&B@&G#@#!^.   .J#&B@@@@@@@&@####~                  
...:::.              :^~?PG#&@@@@@&#@&~. . .:^^^J&@@GB@@@#~  :J#@@@@@#JB@@@#PB@GYP~                 
.::....          :J~77?JYG&@@@@@@@@@@@!          ^G#GB@@@&! ^5@@@@@&J?B@@@&&&&J. .~^                
...::..        .:~5J?JP5P#&@@@@@@@@@@@@7          .?BP5J!^...:!B@&J~5@@@@@GJ7:     :.               
::::::.    ...~!!~7JY5YPB&&&&BGG##@&&&&@5:         ..    .::^!GB?.!#@@@@@P:        :^               
:::^::.   .~7JJ5P5YP5GBP555PGPPGB@@&B#&&@#?.       ..  .:^^?PG?.~P@@@@@&?           ~               
^^^^^:.  .^7PB##G##PBPG5?7?J5BBB#@&#&&&&#B@#J:     .  :^!YBB577B@@@@@&5:            ^.              
^^^^^:.~!^~7JP&&@#@PYG&BBGGB###@@@BYG###&@@@@&5~    .^7YG5!:~G@@@@@@B^              ::              
:::::^P@@BY5B#&&@@@@&##&@&B@@@@@@@@@@@@@@@@@@@@&!.:^?PY7~...^G@@@@@Y.               ::              
::::^J&@&PYG&#&&&&&&&@@5~^~7?YPG#&@@@@@@@@@@@&Y:  .:~:  :^.:7B@@@G~                 .:              
::::!B&@&&&P!!YGBBGPBG^....:^^~~!!?J5G#@@@@@P^           .7B@@@G!                   ..              
:::.:P#@&&@G5GB#PJYG@B^.::^~~^~~!!!!!!?JYPP~            :Y@GY?^                     ..              
^^^^::JBGBB####BPJ7~7&&B~:^^~~~~~!7777777Y5?!^:..       7&#!                         ..                            
```



## What this is
A username, hostname, servername genrator based on Nine Inch Nails lyrics. When needing to name something I always draw a blank. So, I made a script to take lyrics from your favourite band and turn them into short phrase fragments for personal use.

The script:
- Takes lyrics in from an input.txt (which is put into .gitignore for legal reasons)
- pulls out tight phrase fragments (like `human junk`, `broken machine`, `steady decline`)
- optionally tags words by part of speech (noun, verb, adjective)
- generates naming candidates for machines and accounts

## Local Requirements

**spaCy>=3.0.0**

```
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install spacy
python -m spacy download en_core_web_sm
```


<sub> **Attribution & disclaimer**  
*Nine Inch Nails lyrics are copyrighted and are owned by their respective rights holders (including Trent Reznor). This repository is for code only. Lyrics used during development are kept local and are not intended to be stored, published, or redistributed here. Outputs are short, transformed fragments intended for generating names (usernames, hostnames, server names), not for reproducing lyrics.*</sub>


