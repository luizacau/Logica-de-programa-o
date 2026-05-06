possibilidade = [True, False]
print("-"*30)
print("Formula")
print("-"*30)

total_de_linhas = 0
total_F = 0
total_T = 0

variavel = int(input("digite a qt de variaveis (2 ou 3): "))

if variavel == 2:
    qual_formula = input(f'Diigite a formula (use P, Q e R como variaveis:):').lower() 


    for p in possibilidade:
        for q in possibilidade:
                if eval(qual_formula):
                    res_f = 'Verdadeiro'
                    total_T += 1
                else:
                    res_f = 'Falso'
                    total_F += 1
                    
                print(f'P = {p} \tQ = {q} \t \tFormula = {res_f}')
                
                total_de_linhas += 1
                
    print(f"Total de linhas ba tabela = {total_de_linhas}")
    print(f"Total de linhas VERDADE na tabela = {total_T}")
    print(f"Total de linhas MENTIRA na tabela = {total_F}")

    if total_F == 0:
        print("é uma tautologia")
    elif total_T == 0:
        print("é um,a contradção")
    else:
        print("\033[1m[é satisfatoria)\033[0m")
        
elif variavel == 3:
    qual_formula = input(f'Diigite a formula (use P, Q e R como variaveis:):').lower() 


    for p in possibilidade:
        for q in possibilidade:
            for r in possibilidade:
                if eval(qual_formula):
                    res_f = 'Verdadeiro'
                    total_T += 1
                else:
                    res_f = 'Falso'
                    total_F += 1
                    
                print(f'P = {p} \tQ = {q} \tR = {r} \tFormula = {res_f}')
                
                total_de_linhas += 1
                
    print(f"Total de linhas ba tabela = {total_de_linhas}")
    print(f"Total de linhas VERDADE na tabela = {total_T}")
    print(f"Total de linhas MENTIRA na tabela = {total_F}")

    if total_F == 0:
        print("é uma tautologia")
    elif total_T == 0:
        print("é um,a contradção")
    else:
        print("\033[1m[é satisfatoria)\033[0m")
        
else:
    print("Valor incorreto!")