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
    spark = SparkSession.builder.appName('test').getOrCreate()
    sc = spark.sparkContext

    df = spark.read.json('s3://zeeon-polygon-data/dev/ticker_id=1/')

    print(WELCOME_IMAGE)
    print('\n')
    print(df.schema)
    print('\n')

    count = df.count()
    print('\n')
    print(f'#### Record amount: {count}')
    print('\n')
