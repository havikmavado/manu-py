print("ola, você!")

# nome = "joão"

# senha = input("digite uma senha: ")


# if senha == "abobora":
#     print("senha correta!!!")
# elif senha == "chevette":
#     print("senha correta!!!")
# else:
#     print("senha errada!")

print("ola bem vindo ao bot da manu ;P")
opc = input("digite um valor de 1 a 10: ")

match opc:
    case "1":
        print("falar com atendente")
        atendente = input("qual voce quer falar RH ou SAC?: ")
        if atendente == "RH":
            print("iremos estabelecer a conexao com o RH//aguarde...")
        elif atendente == "SAC":
            print("vamos estabelecer conexao com o SAC//aguarde...")
        else:
            print("OPCAO NAO DISPONIVEL")
    case "2":
        print("segunda via do boleto")
        print("qual é a forma de pagamento?")
        form_pag = input("debito ou boleto: ")
        if form_pag == "debito":
            print("pagando com debito...")
        elif form_pag == "boleto":
            print("pagando com boleto...")
        else:
            print("pagamento invalido selecione outra forma...")
    case "3":
        print("fale com suporte por ia")
        print("qual IA voce deseja?")
        ia = input("CHATBOT ou BANKAI: ")
        if ia == "chatbot":
            print("entrando em contato com chatbot...")
        elif ia == "bankai":
            print("entrando em contato com bankai...")
        else:
            print("ia invalida seu burro")        
    case "4":
        print("fale o poblema tecnico:")
        recl = input("digite seu problema: ")
        if recl == "nao abre":
            print("reinicie o aplicativo")
        elif recl == "nao responde":
            print("recarregue a pagina") 
        elif recl == "perdi meu progresso":
            print("aperte ctrl + Z")
        else:
            print("nao podemos ajudar desculpa...")           
        print("obrigado pela cooperaçao")
    case "5":
        print("fale com um caixa")
        print("qual caixa voce quer falar ")
        cax = input("zezo, cooper, jorge ou shrek")
        if cax == "shrek":
            print("entrando em contato com shrek")
        elif cax == "zezo":
            print("entrando em contato com zezo")  
        elif cax == "cooper":
            print("entrando em contato com cooper")
        elif cax == "jorge":
            print("entrando em contato com jorge")  
        else:
            print("caixa inexistente ou nao disponivel")         


    case "6":
        print("quanto dinheiro voce possui:")
        din = float(input("digite o valor "))
        if din == 0:
            print("sem dinheiro")
        elif din <= 120:
            print("da pra comer algo basico pelo menos")
        elif din <= 500:
            print("gaste bem mas nao exagere")
        elif din >= 700:
            print("compra algo legal ou o gta 6")
        else:
            print("valor invalido")
    case "7":
        print("soma de dinheiro:")
        num_one = float(input("quanto voce tem "))
        num_two = float(input("quanto voce ganhara? "))
        soma = num_one + num_two
        if num_two <= 100:
            print("ta no lucro")
        elif num_two <= 500:
            print("oloco")
        elif num_two >= 1000:
            print("humilhou") 
        else:
            print ("pobre")   

        print(f"a soma deu {soma}")
    case "8":
        print("pedir comida:")
        print("hamburguer, pizza, sushi ou frango frito?")
        comi = input("o que voce vai pedir?:  ")
        if comi == "hamburger":
            print("sera 20 reais")
        elif comi == "pizza":
            print("sera 70 reais")
        elif comi == "sushi":
            print("sera 85 reais")
        elif comi == "frango frito":
            print("sera 55 reais")
        else:
            print("come nada entao betinha")                 
        

    case "9":
        print("subtraçao de dinheiro:")
        sub_um = float(input("quanto de dinheiro voce tem? "))
        sub_two = float(input("quanto voce tera que dar ou gastar? "))
        sub = sub_um - sub_two
        print("voce ficara com", sub)
        if sub_two <= 100:
            print("putz")
        elif sub_two <= 500:
                print("ferrou")
        elif sub_two >= 1000:
                print("humilhado") 
        else:
            print ("pobre") 
    case "10":
        print("bebidas")
        print("qual bebida voce quer?")
        bebi = input("coca ou pepsi  ")
        if bebi == "coca":
            print("pedindo coca...")
        elif bebi == "pepsi":
            print("pedindo pepsi...")
        else:
            print("ja que nao escolheu// pedindo it...")    
    case _:
        print("INVALIDO")
