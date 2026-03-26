import time
import os
#CONTADORES
cont_tabuada = 0
cont_calculadora = 0
cont_fatorial = 0
cont_velocidade_media = 0
cont_lei_newton = 0
cont_energia_cinetica = 0
cont_juros_simples = 0
#FUNÇÕES MATEMÁTICA
#>Tabuada
def tabuada():
    global cont_tabuada
    cont_tabuada += 1

    while True:
        os.system('cls') 
        print('-'*30)
        print('|    TABUADA               |')
        print('-'*30)
        print('-'*80)
        print('| Você sabia?                                                                 |')
        print('| O termo "tabuada" vem de "tábua", referindo-se às tábuas de argila          |')
        print('| ou pedra usadas para cálculos.                                              |')
        print('-'*80)
        time.sleep(2)
        print('='*30)
        num = int(input('Digite um número: '))
        if num < 1:
            print('Digite um número válido!')
            time.sleep(0.2)
            continue
        print('='*30)
        print(f'|   TABUADA DO {num}       |')
        print('='*30)
        for i in range(1,11):
            print(f'{num} × {i} = {num * i}')
            time.sleep(0.3)
        print('-'*30)
        con = int(input('Continuar? \n1- Sim \n2- Não \n'))
        print('-'*30)
        if con == 2:
            os.system('cls')
            print('Até mais...')
            time.sleep(1)
            break
        time.sleep(0.1)
#>Calculadora
def calculadora():
    global cont_calculadora
    cont_calculadora += 1

    while True:
        os.system('cls')
        print('='*30)
        print('|  CALCULADORA               |')
        print('='*30)
        time.sleep(0.1)
        print('-'*80)
        print('| Você sabia?                                                                 |')
        print('| A Pascalina (1642), criada pelo matemático francês Blaise Pascal, foi       |')
        print('| uma das primeiras calculadoras mecânicas.                                   |')
        print('-'*80)
        time.sleep(2)
        print('Escolha uma operação matemática:')
        time.sleep(0.4)
        print('1- (+) \n2- (-) \n3- (×) \n4- (÷) \n5- Sair')
        time.sleep(0.1)

        print('-'*30)
        ope = int(input('Opção: '))
        print('-'*30)
        if ope == 5:
            os.system('cls') 
            print('Até mais...')
            time.sleep(0.2)
            break
        elif ope < 1 or ope > 5:
            print('Digite uma operação válida!')
            time.sleep(0.7)
            continue
        num1 = float(input('Digite o 1º número: '))
        num2 = float(input('Digite o 2º número: ')) 

        print('-'*30)
        time.sleep(0.3)
        if ope == 1:
            print(f'{num1} + {num2} = {num1 + num2}')
        elif ope == 2:
            print(f'{num1} - {num2} = {num1 - num2}')
        elif ope == 3:
            print(f'{num1} × {num2} = {num1 * num2:.2f}')
        elif ope == 4:
            if num2 == 0:
                print('Não é possível divisão por 0!')
            else:
                print(f'{num1} ÷ {num2} = {num1 / num2:.2f}')
                time.sleep(0.4)
        con = int(input('\nQuer continuar? \n1- Sim \n2- Não \n'))
        if con == 2:
            os.system('cls')
            print('Até mais...')
            time.sleep(1.5)
            break
        time.sleep(0.2)
        print('-'*30)
#>Fatorial
def fatorial():
    global cont_fatorial
    cont_fatorial += 1

    while True:
        os.system('cls')
        time.sleep(0.2)
        print('='*30)
        time.sleep(0.2)
        print('|        FATORIAL             |')
        time.sleep(0.2)
        print('='*30)
        time.sleep(0.2)
        print('-'*80)
        print('| Você sabia?                                                                |')
        print('| 50! é um número gigantesco, muito maior que o número de átomos na Terra    |')
        print('| (~10^50) e no universo observável (~10^80). Mesmo assim, ele ainda é       |')
        print('| menor que o número de maneiras de embaralhar um baralho (52!).             |')
        print('-'*80)
        time.sleep(2)

        num = int(input('Digite um número (0 a 50): '))
        
        if num < 0 or num > 50:
            print('Digite um número válido (0 a 50)!')
            time.sleep(0.3)
            continue
        
        fatorial = 1
        for i in range(1, num+1):
            fatorial = fatorial * i
        
        print(f'\nO fatorial de {num} é: {fatorial}')
        if num == 50:
            print('Uau! 50! é gigantesco, você superou o número de átomos da Terra.')
        
        time.sleep(1)
        con = int(input('\nQuer continuar? \n1- Sim \n2- Não \n'))
        if con == 2:
            os.system('cls')
            print('Até mais...')
            time.sleep(1.5)
            break
        print('-'*30)
        time.sleep(0.3)
#FUNÇÕES FÍSICA               
#>Velocidade Média
def velocidade_media():
    global cont_velocidade_media
    cont_velocidade_media += 1

    while True:
        os.system('cls')
        print(30*'=')
        print('|    VELOCIDADE MÉDIA       |')
        print(30*'=')
        time.sleep(0.2)
        print(80*'-')
        print('| Você sabia?                                                                 |')
        print('| Embora pareçamos parados, a Terra gira em seu eixo a aproximadamente        |')
        print('| 1670 km/h, orbita o Sol a cerca de 107.000 km/h, e o sistema solar gira     |')
        print('| em torno do centro da Via Láctea a uma velocidade média de cerca de         |')
        print('| 828.000 km/h.                                                               |')
        print(80*'-')
        time.sleep(2.2)
        print('Fórmula da velocidade média: \nVm = ΔS / Δt \nOnde ΔS é o deslocamento e Δt é o intervalo de tempo')
        time.sleep(0.2)
        print(80*'-')
        time.sleep(0.2)
        print('DICA: 1 km = 1000 m | 1 h = 3600')
        time.sleep(1)
        des_i = float(input('Deslocamento inicial: '))
        des_f = float(input('Deslocamento final: '))
        print(30*'-')
        delta_s = des_f - des_i
        tem_i = float(input('Tempo inicial: '))
        tem_f = float(input('Tempo final: '))
        print(30*'-')
        delta_t = tem_f - tem_i
        if delta_t == 0:
            print("O intervalo de tempo não pode ser zero.")
            time.sleep(0.4)
            continue
        conversao_1 = int(input('Fazer conversão de km para m? \n1- Sim \n2- Não \n'))
        time.sleep(0.3)
        conversao_2 = int(input('Fazer conversão de h para s? \n1- Sim \n2- Não \n'))
        
        if conversao_1 == 1:
            delta_s = delta_s * 1000
            print(f'{delta_s:.2f} m')
            time.sleep(0.3)
        else:
            print(delta_s,'km')
            time.sleep(0.3)


        if conversao_2 == 1:
            delta_t = delta_t * 3600
            print(f'{delta_t:.2f} s')
            time.sleep(0.3)
        else:
            print(delta_t,'h')
            time.sleep(0.3)

            
        if conversao_1 == 1 and conversao_2 == 1:
            unidade = 'm/s' 
        elif conversao_1 == 1 and conversao_2 == 2:
            unidade = 'm/h'
        elif conversao_1 == 2 and conversao_2 == 2:
            unidade = 'km/h'
        elif conversao_1 == 2 and conversao_2 == 1:
            unidade = 'km/s' 
        
        velo = delta_s / delta_t
        print(f'A velocidade média é de: \n{velo:.2f} {unidade}')
        print(30*'-')
        time.sleep(0.65)
        con = int(input('Quer continuar? \n1- Sim \n2- Não \n'))
        if con == 1:
            continue
        else:
            os.system('cls')
            print('Até mais...')
            time.sleep(1)
            break


#2º lei de newton
def lei_de_newton():
    global cont_lei_newton
    cont_lei_newton += 1

    while True:
        os.system('cls') 
        print(30*'=')
        time.sleep(0.3)
        print('|    2º LEI DE NEWTON     |')
        time.sleep(0.3)
        print(30*'=')
        time.sleep(0.3)
        print(80*'-')
        print('| Você sabia?                                                                 |')
        print('| A 2ª Lei de Newton, criada por Isaac Newton, diz que F = m · a.             |')
        print('| Curiosidade: quanto maior a massa, mais difícil é acelerar um objeto;       |')
        print('| por isso é mais fácil empurrar um carrinho vazio do que um cheio.           |')
        print('| Outra curiosidade é que o peso também usa essa lei (P = m · g), e é         |')
        print('| graças a ela que foguetes conseguem sair da Terra ao produzir grande        |')
        print('| força.                                                                      |')
        print(80*'-')
        time.sleep(3)
        print(80*'-')
        print('Dica: m = massa(kg) | a = aceleração(m/s²)')
        time.sleep(0.4)
        print(30*'-')
        m = float(input('Digite a massa do corpo: '))
        if m <= 0:
            print('Digite um número de massa válido!')
            time.sleep(0.3)
            continue
        a = float(input('Digite a aceleração do corpo: '))
        f = m * a
        print(30*'-')
        print(f'A força do corpo é de {f:.2f} N')
        time.sleep(0.3)
        if f < 10:
            print('Força muito pequena — semelhante a levantar um caderno.')
        elif 10 <= f < 100:
            print('Força pequena — como empurrar uma cadeira ou mochila.')
        elif 100 <= f < 1000:
            print('Força média — semelhante a empurrar uma moto ou geladeira.')
        elif 1000 <= f < 5000:
            print('Força grande — comparável à força que um carro faz ao acelerar.')
        else:
            print('Força muito grande — nível de motores, caminhões ou foguetes!')
        print(30*'-')
        time.sleep(3)
        con = int(input('Quer continuar? \n1- Sim \n2- Não \n'))
        if con == 1:
            continue
        else:
            os.system('cls')
            print('Até mais...')
            break


            
def energia_cinetica():
    global cont_energia_cinetica
    cont_energia_cinetica += 1

    while True:
        os.system('cls')
        print(30*'=')
        time.sleep(0.3)
        print('|    ENERGIA CINÉTICA        |')
        time.sleep(0.3)
        print(30*'=')
        time.sleep(0.3)
        print(80*'-')
        print('| Você sabia?                                                                 |')
        print('| Tudo que se move tem energia cinética! A fórmula é Ec = m · v² / 2.         |')
        print('| Isso significa que se você correr duas vezes mais rápido, sua energia       |')
        print('| não dobra, ela quadruplica!                                                 |')
        print(80*'-')
        time.sleep(3)
        print('| DICA: m = massa(kg)| v = velocidade(m/s)                                   |')
        time.sleep(0.3)
        print(80*'-')
        m = float(input('Digite a massa do corpo em movimento: '))
        time.sleep(0.3)
        while m <= 0:
            print('Digite um número de massa válido!')
            time.sleep(0.5)
            m = float(input('Digite a massa do corpo em movimento: '))

        v = float(input('Digite a velocidade do corpo: '))
        while v < 0:
            print('Digite um número de velocidade válido!')
            time.sleep(0.4)
            v = float(input('Digite a velocidade do corpo: '))
            print(30*'-')
        print('Qual a unidade da velocidade?')
        print('1- km/h')
        print('2- m/s')
        unidade = int(input('Escolha: '))

        if unidade == 1:
            v = v / 3.6
            

        ec = (m * (v**2)) / 2
        print(f'Energia cinética de {ec:.2f} J (Joules)')
        time.sleep(0.3)
        if ec < 100:
            print('Energia baixa — movimento leve.')
        elif 100 <= ec < 10000:
            print('Energia média — como uma moto em movimento.')
        else:
            print('Energia alta — impacto forte, como um carro rápido.')
        time.sleep(0.8)
        print(30*'-')
        time.sleep(0.3)

        con = int(input('Quer continuar? \n1- Sim \n2- Não \n'))
        if con == 1:
            continue
        else:
            os.system('cls')
            print('Até mais...')
            break

def juros_simples():
    global cont_juros_simples
    cont_juros_simples += 1

    while True:
        os.system('cls')
        print('='*80)
        print('|    JUROS SIMPLES    |')
        print('='*80)
        print('-'*80)
        print('| O conceito de cobrar pelo uso do dinheiro surgiu muito antes das      |')
        print('| moedas metálicas. Na Suméria (cerca de 3000 a.C.), os empréstimos     |')
        print('| eram feitos com grãos e gado. Como as sementes plantadas geravam mais |')
        print('| grãos e os animais se reproduziam, era considerado "natural" devolver |')
        print('| uma quantidade maior do que a emprestada.                             |')
        time.sleep(3)
        print('-'*80)
        print('-'*30)
        print('Fórmula: J = C × i × t')
        print('-'*30)
        time.sleep(0.3)
        print('Dica: \nC = Capital inicial \ni = Taxa de juros (em %) \nt = Tempo (meses)')
        time.sleep(0.8)
        print('-'*30)
        time.sleep(1)
        print('\nQuanto você quer investir hoje?')
        capi = float(input('Valor: '))
        while capi < 0:
            print('O valor não pode ser negativo! \nDigite novamente!')
            time.sleep(0.3)
            capi = float(input('Digite o valor inicial: '))
        print('-'*30)
        
        taxa = float(input('Taxa de juros (% ao mês): '))
        while taxa < 0:
            print('A taxa não pode ser negativa! \nDigite novamente!')
            time.sleep(0.4)
            taxa = float(input('Taxa de juros (% ao mês): '))
        print('-'*30)

        print('Por quantos meses?')
        tempo = int(input('Tempo (meses): '))
        while tempo < 0:
            print('O tempo não pode ser negativo! \nDigite novamente!')
            time.sleep(0.6)
            tempo = int(input('Tempo (meses): '))

        juros = capi * (taxa / 100) * tempo
        montante = capi + juros
        print(f'Juros gerados: R$ {juros:.2f}')

        print('============================================')
        print('|    RESULTADO DO SEU INVESTIMENTO          |')
        time.sleep(0.3)
        print('==============================================')
        time.sleep(0.3)
        print(f'|   Você investiu:      R$ {capi:.2f}         |')
        time.sleep(0.5)
        print(f'|   Taxa:               {taxa}% ao mês        |')
        time.sleep(0.5)
        print(f'|   Tempo:              {tempo} meses         |')
        time.sleep(0.5)
        print(f'|   Juros recebidos:    R$ {juros:.2f}        |')
        time.sleep(0.5)
        print(f'|   Montante final:     R$ {montante:.2f}     |')
        time.sleep(1)
        print('  ==============================================')
        time.sleep(0.01)
        print('========================================================================')
        print('|    O QUE É MONTANTE?                                                   |')
        time.sleep(0.3)
        print('| Montante é o valor TOTAL que você tem no final do investimento.        |')
        time.sleep(1)
        print('| É a soma do seu dinheiro inicial + os juros que ele rendeu.            |')
        time.sleep(1)
        print(f'| Você colocou R$ {capi:.2f} e ganhou R$ {juros:.2f} de juros.          |')
        time.sleep(1)
        print(f'| No final, seu dinheiro virou R$ {montante:.2f}!                       |')
        time.sleep(1)
        print('  ========================================================================')
        time.sleep(0.5)

        con = int(input('Quer continuar? \n1- Sim \n2- Não \n'))
        if con == 1:
            continue
        else:
            os.system('cls')
            print('Até mais...')
            break


def historico_estudos():
    while True:
        os.system('cls')
        print('='*50)
        time.sleep(1)
        print('|              HISTÓRICO DE ESTUDOS              |')
        time.sleep(0.3)
        print('='*50)
        time.sleep(0.3)
        print('   > MATEMÁTICA')
        time.sleep(0.3)
        print(f'   Tabuada:      {cont_tabuada} vez(es)')
        time.sleep(0.3)
        print(f'   Calculadora:  {cont_calculadora} vez(es)')
        time.sleep(0.3)
        print(f'   Fatorial:     {cont_fatorial} vez(es)')
        time.sleep(0.3)
        print(50*'=')
        print('   > FÍSICA')
        time.sleep(0.4)
        print(f'   Velocidade Média:  {cont_velocidade_media} vez(es)')
        time.sleep(0.6)
        print(f'   2ª Lei de Newton:  {cont_lei_newton} vez(es)')
        time.sleep(0.6)
        print(f'   Energia Cinética:  {cont_energia_cinetica} vez(es)')
        time.sleep(1)
        print(50*'=')
        print('   > FINANÇAS')
        time.sleep(0.8)
        print(f'   Juros Simples:     {cont_juros_simples} vez(es)')
        time.sleep(0.7)
        total = (cont_tabuada + cont_calculadora + cont_fatorial +cont_velocidade_media + cont_lei_newton + cont_energia_cinetica + cont_juros_simples)
    
        print('='*50)
        time.sleep(0.4)
        print(f'|  TOTAL DE ACESSOS: {total} SESSÃO(ÕES) DE ESTUDO    |')
        time.sleep(0.4)
        print('='*50)
        
        if total == 0:
            print('Você ainda não estudou nada hoje. Vamos começar?')
        elif total < 5:
            print('Bom início! Continue estudando um pouco todos os dias.')
        elif total < 10:
            print('Ótimo ritmo! Você está construindo hábitos de estudo sólidos.')
        else:
            print('Incrível! Mais de 10 acessos — você é dedicado!')
        print(50*'=')
        time.sleep(1.2)
        input('Digite qualquer tecla para voltar ao menu inicial ')
        os.system('cls')
        break



#========================
# MENU PRINCIPAL
#========================

os.system('cls')
while True:
    print('='*30)
    time.sleep(0.4)
    print('|    LOOP DE ESTUDOS         |')
    time.sleep(0.4)
    print('='*30)
    time.sleep(0.4)
    print('-'*30)
    time.sleep(0.4)
    print('|    MENU PRINCIPAL          |')
    time.sleep(0.4)
    print('-'*30)
    time.sleep(0.4)
    print('1- Estudar Matemática')
    time.sleep(0.4)
    print('2- Estudar Física')
    time.sleep(0.4)
    print('3- Estudar Finanças')
    time.sleep(0.4)
    print('4- Histórico de estudos')
    time.sleep(0.4)
    print('5- Estudar mais tarde')
    time.sleep(0.4)
    print('-'*30)
    time.sleep(0.4)
    opc = int(input('Digite uma opção: '))
    time.sleep(0.4)
    print('-'*30)
    if opc == 5:
        os.system('cls') 
        print('Até já...')
        time.sleep(0.5)
        break
    while opc < 1 or opc > 5:
        print('Digite uma opção válida')
        opc = int(input('Digite uma opção: '))
    if opc == 1:
        while True:
            os.system('cls') 
            print('='*30)
            time.sleep(0.4)
            print('|        MATEMÁTICA          |')
            time.sleep(0.4)
            print('='*30)
            time.sleep(0.4)
            print('-'*30)
            time.sleep(0.4)
            print('1- Tabuada \n2- Calculadora \n3- Fatorial \n4- Sair')
            time.sleep(0.4)
            print('-'*30)
            time.sleep(0.4)
            opc_mat = int(input('Digite uma opção: '))
            time.sleep(0.4)
            print('-'*30)
            time.sleep(0.4)
            while opc_mat < 1 or opc_mat > 4:
                print('Digite uma opção válida!')
                time.sleep(1)
                opc_mat = int(input('Digite uma opção: '))
            if opc_mat == 4:
                print('Voltando ao menu principal...\n')
                time.sleep(1.2)
                os.system('cls')
                break
            elif opc_mat == 1:
                tabuada()
            elif opc_mat == 2:
                calculadora()
            else:
                fatorial()
    elif opc == 2:
        while True:
            os.system('cls')
            print(30*'=')
            time.sleep(0.4)
            print('|        FÍSICA              |')
            time.sleep(0.4)
            print(30*'=')
            time.sleep(0.4)
            print('1- Velocidade média')
            time.sleep(0.4)
            print('2- 2º Lei de Newton')
            time.sleep(0.4)
            print('3- Energia cinética')
            time.sleep(0.4)
            print('4- Sair')
            time.sleep(0.4)
            print(30*'-')
            opc_f = int(input('Digite uma opção: '))
            time.sleep(0.4)
            print('-'*30)
            time.sleep(0.4)
            if opc_f == 4:
                print('Voltando ao menu principal...\n')
                time.sleep(1.3)
                os.system('cls')
                break
            if opc_f < 1 or opc_f > 4:
                print('Digite uma opção válida!')
                time.sleep(0.6)
            elif opc_f == 1:
                velocidade_media()
            elif opc_f == 2:
                lei_de_newton()
            else:
                energia_cinetica()
    elif opc == 3:
            while True:
                os.system('cls')
                print(30*'=')

                time.sleep(1)
                print('|    FINANÇAS                 |')
                time.sleep(0.5)
                print(30*'=')
                print(30*'-')
                time.sleep(0.5)
                print('1- Juros simples')
                print('2- Sair')
                print('-'*30)
                opc_fin = int(input('Digite uma opção: '))
                time.sleep(0.5)
                print('-'*30)
                time.sleep(1)
                if opc_fin == 2:
                    print('Voltando ao menu principal...\n')
                    time.sleep(1.3)
                    os.system('cls')
                    break
                while opc_fin < 1 or opc_fin > 3:
                    print('Digite uma opção válida!')
                    opc_fin = int(input('Digite uma opção: '))
                    time.sleep(0.8)
                if opc_fin == 1:
                    juros_simples()
    elif opc == 4:
        historico_estudos()
