import argparse

from pyspark.sql import SparkSession


WELCOME_IMAGE = """
           __.                                              
        .-".'                      .--.            _..._    
      .' .'                     .'    \\       .-""  __ ""-. 
     /  /                     .'       : --..:__.-""  ""-. \\
    :  :                     /         ;.d$$    sbp_.-""-:_:
    ;  :                    : ._       :P .-.   ,"TP        
    :   \\                    \\  T--...-; : d$b  :d$b        
     \\   `.                   \\  `..'    ; $ $  ;$ $        
      `.   "-.                 ).        : T$P  :T$P        
        \\..---^..             /           `-'    `._`._     
       .'        "-.       .-"                     T$$$b    
      /             "-._.-"               ._        '^' ;   
     :                                    \\.`.         /    
     ;                                -.   \\`."-._.-'-'     
    :                                 .'\\   \\ \\ \\ \\         
    ;  ;                             /:  \\   \\ \\ . ;        
   :   :                            ,  ;  `.  `.;  :        
   ;    \\        ;                     ;    "-._:  ;        
  :      `.      :                     :         \\/         
  ;       /"-.    ;                    :                    
 :       /    "-. :                  : ;                    
 :     .'        T-;                 ; ;        
 ;    :          ; ;                /  :        
 ;    ;          : :              .'    ;       
:    :            ;:         _..-"\\     :       
:     \\           : ;       /      \\     ;      
;    . '.         '-;      /        ;    :      
;  \\  ; :           :     :         :    '-.      
'.._L.:-'           :     ;    bug   ;    . `. 
                     ;    :          :  \\  ; :  
                     :    '-..       '.._L.:-'  
                      ;     , `.                
                      :   \\  ; :                
                      '..__L.:-'         
"""


if __name__ == '__main__':

    parse = argparse.ArgumentParser()
    parse.add_argument(
        '-n',
        '--name',
        help='Specify a name',
        type=str,
        required=False,
        default='Data Engineer'
    )
    name = parse.parse_args().name

    spark = SparkSession.builder.appName('test').getOrCreate()
    sc = spark.sparkContext

    print(WELCOME_IMAGE)
    print(f'Welcome {name}')
