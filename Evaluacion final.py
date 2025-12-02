
validar=False
usuarios={10901:{'nombre':'Catalina Forero','contraseña':'Qwe1rt#a','pin':613902,'saldo':10000},
    11123:{'nombre':'Miguel Triana','contraseña':'A123bx$n','pin':190100,'saldo':20000}}
print('Bienvendido al sistema')
print('Tiene 3 oportunidades para ingresar \n')
for a in range (3):
    ced=int(input('Ingrese su cedula: '))
    if ced in usuarios:
        print(f'Bienvenido {usuarios[ced]['nombre']}')
        validar=True
        for a in range (3):
            contra=input('Ingrese su contraseña: ')
            if contra == usuarios[ced]['contraseña']:
                validar=True
                saldo_new=usuarios[ced]['saldo']
                cons=[]
                ret=[]
                print('''\n Menu 
                1.ver saldo
                2.consignar
                3.retirar
                4. ver movimientos
                5.salir''')
                opc=int(input('Ingrese una de las opciones: '))
                while opc!=5:
                    match opc:
                        case 1:
                            print(f'su saldo es {saldo_new}')
                        case 2:
                            con=int(input('Ingrese monto a consignar (minimo 5000$): '))
                            if con >= 5000:
                                saldo_new=saldo_new+con
                                print('Su consignacion fue exitosa')
                                cons.append(con)
                                validar=True
                            else:
                                validar=False
                                print('Error, monto insuficiente')
                                input("presione tecla para continuar ")
                        case 3:
                            pin=int(input('ingrese su pin para entrar: '))
                            if pin == usuarios[ced]['pin']: 
                                con=int(input('Ingrese monto a retirar (minimo 5000$): '))
                                validar=True
                                if con >= 5000:
                                    validar=True
                                    saldo_new=saldo_new-con
                                    print('Su retiro fue exitoso')
                                    ret.append(con)
                                else:
                                    validar=False
                                    print('Error, monto insuficiente')  
                            else:
                                validar=False
                                print('Pin incorrecto')             
                        case 4:
                            print(f'Sus consignaciones han sido {cons}')
                            print(f'Sus retiros han sido {ret}')
                        case _:
                            print('Opcion invalida')
                    print('''Menu \n
                    1.ver saldo
                    2.consignar
                    3.retirar
                    4. ver movimientos
                    5.salir''')
                    opc=int(input('Ingrese una de las opciones: '))
                print(f'Hasta luego {usuarios[ced]['nombre']}')
                validar=True
                break
            else:
                validar=False
                print('Contraseña incorrecta')
        break                     
    else:
        validar=False
        print('Documento no existe') 
if validar== True:
    print( ) 
if not validar:
    print('Demasiados intento, saliendo')   