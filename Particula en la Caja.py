#!/usr/bin/env python
# coding: utf-8

# # Experimento Particula en la caja

# Para correr sus cálculos debe presionar el boton ▶️ o bien shift+enter sobre cada celda
# Este código fue adaptado desde LibreText, https://chem.libretexts.org/Ancillary_Materials/Interactive_Applications/Jupyter_Notebooks/Particle_in_an_Infinite_Potential_Box_(Python_Notebook)
# 
# Primero, hay que importar las librerias de los gráficos, es normal que la primera vez que cargan las librerias de matplot, estas se demoren un poco. Pero al cheuear en la sub siguiente celda, podemos ver si el sistema está listo.

# In[11]:


import matplotlib as mpl # matplotlib library for plotting and visualization
import matplotlib.pylab as plt # matplotlib library for plotting and visualization
import numpy as np #numpy library for numerical manipulation, especially suited for data arrays


# 
# Vamos a agregar un borrador de warnings para que no haya problemas con las celdas, y agregamos las librerias necesarias para hacer los cálculos. Es normal que salgn warnings, estos no siempte interfieren con el trabajo.

# In[12]:


import warnings
warnings.filterwarnings('ignore')


# In[13]:


import sys # Chequeo de la version del Python del sistema
import IPython # Chequeo de la version de IPython
print("Python version = {}".format(sys.version))
print("IPython version = {}".format(IPython.__version__))
print("Matplotlib version = {}".format(plt.__version__))
print("Numpy version = {}".format(np.__version__))


# La siguiente celda hace que los gráficos queden embebidos com la celda. Si desea que los graficos salgan en otra pagina, comente el codigo o bien no corra la linea

# In[14]:


#%matplotlib inline


# # Funciones de Onda y densidad en Particula en la caja

# Proceda seleccionando las celdas y dando enter + shift o play. 
# Para sacar las gráficas, seleccione la celda con el gráfico, comience a copiar desde el texto que indica la longitud y el n seleccionado. Despues pegue en un archivo de texto.

# In[15]:


import matplotlib.pyplot as plt
import numpy as np

# Definimos la funcion de onfa
def psi(x,n,L): return np.sqrt(2.0/L)*np.sin(float(n)*np.pi*x/L)

# Ingreso de las variables por el usuario
n = int(input("Escriba el valor del numero cuantico n = "))
L = float(input("Escriba la distancia de la caja en Angstroms = "))

# Hacirndo el grafico de la Funcion de Onda
plt.rcParams.update({'font.size': 18, 'font.family': 'STIXGeneral', 'mathtext.fontset': 'stix'})
x = np.linspace(0, L, 900)
fig, ax = plt.subplots()
lim1=np.sqrt(2.0/L) # Valor maximo de la funcion de Onda
ax.axis([0.0,L,-1.1*lim1,1.1*lim1]) # Definir los limites del grafico
str1=r"$n = "+str(n)+r"$"
ax.plot(x, psi(x,n,L), label=str1, color="green", linewidth=2.8) # Grafico de la funcion de onda
ax.hlines(0.0, 0.0, L, linewidth=1.0, linestyle='--', color="black") # Linea horizontal en cero
# Etiquetas, leyendas, etc
ax.legend(loc=2);
ax.set_xlabel(r'$L$')
ax.set_ylabel(r'$\psi_n(x)$')
plt.title('Función de Onda')
plt.legend(bbox_to_anchor=(1.1, 1), loc=2, borderaxespad=0.0)

# Grafico de densidad de Probabilidad
fig, ax = plt.subplots()
ax.axis([0.0,L,0.0,lim1*lim1*1.1])
str1=r"$n = "+str(n)+r"$"
ax.plot(x, psi(x,n,L)*psi(x,n,L), label=str1, linewidth=2.8)
ax.legend(loc=2);
ax.set_xlabel(r'$L$')
ax.set_ylabel(r'$|\psi_n|^2(x)$')
plt.title('Densidad de Probabilidad')
plt.legend(bbox_to_anchor=(1.1, 1), loc=2, borderaxespad=0.0)

# Show the plots on the screen once the code reaches this point
plt.show()


# 
# # En esta parte vamos a comparar cajas de distintas dimensiones utilizando el n que ya definimos en el paso anterior
# 

# ¿Qué ocurre con la λ de función de onda? ¿Observa algún cambio en 𝜈?

# In[16]:


### import matplotlib.pyplot as plt
import numpy as np

# Leyendo las distancias de la caja, asegurandose que no sean mayores a 20 A
L = 100.0
while(L>20.0):
    L1 = float(input("Para comparar las funciones de onda en dos cajas de longitudes diferentes, escriba el valor de L en la primera caja\n(con límite de 20 Angstroms) = "))
    L2 = float(input("Escriba el valor de L de la segunda caja (no más de 20 Angstroms) = "))
    L = max(L1,L2)
    if(L>20.0):
        print ("Las longitudes no deben ser mayores a 20 A. Por favor escriba nuevamente las longitudes.\n")

# Gráficos de la Funcion de Onda y densidad de Probabilidad 
plt.rcParams.update({'font.size': 18, 'font.family': 'STIXGeneral', 'mathtext.fontset': 'stix'})
fig, ax = plt.subplots(figsize=(12,6))
ax.spines['right'].set_color('none')
ax.xaxis.tick_bottom()
ax.spines['left'].set_color('none')
ax.axes.get_yaxis().set_visible(False)
ax.spines['top'].set_color('none')
val = 1.1*max(L1,L2)
X1 = np.linspace(0.0, L1, 900,endpoint=True)
X2 = np.linspace(0.0, L2, 900,endpoint=True)
ax.axis([-0.5*val,1.5*val,-np.sqrt(2.0/L),3*np.sqrt(2.0/L)])
ax.set_xlabel(r'$X$ [$\AA$]')
strA="$\psi_n$"
strB="$|\psi_n|^2$"
ax.text(-0.12*val, 0.0, strA, rotation='vertical', fontsize=30, color="black")
ax.text(-0.12*val, np.sqrt(4.0/L), strB, rotation='vertical', fontsize=30, color="black")
str1=r"$L = "+str(L1)+r"$ A"
str2=r"$L = "+str(L2)+r"$ A"
ax.plot(X1,psi(X1,n,L1)*np.sqrt(L1/L), color="red", label=str1, linewidth=2.8)
ax.plot(X2,psi(X2,n,L2)*np.sqrt(L2/L), color="blue", label=str2, linewidth=2.8)
ax.plot(X1,psi(X1,n,L1)*psi(X1,n,L1)*(L1/L) + np.sqrt(4.0/L), color="red", linewidth=2.8)
ax.plot(X2,psi(X2,n,L2)*psi(X2,n,L2)*(L2/L) + np.sqrt(4.0/L), color="blue", linewidth=2.8)
ax.margins(0.00)
ax.legend(loc=9)
str2="$V = +\infty$"
ax.text(-0.3*val, 0.5*np.sqrt(2.0/L), str2, rotation='vertical', fontsize=25, color="black")
ax.vlines(0.0, -np.sqrt(2.0/L), 2.5*np.sqrt(2.0/L), linewidth=4.8, color="red")
ax.vlines(L1, -np.sqrt(2.0/L), 2.5*np.sqrt(2.0/L), linewidth=4.8, color="red")
ax.vlines(0.0, -np.sqrt(2.0/L), 2.5*np.sqrt(2.0/L), linewidth=4.8, color="blue")
ax.vlines(L2, -np.sqrt(2.0/L), 2.5*np.sqrt(2.0/L), linewidth=4.8, color="blue")
ax.hlines(0.0, 0.0, L, linewidth=1.8, linestyle='--', color="black")
ax.hlines(np.sqrt(4.0/L), 0.0, L, linewidth=1.8, linestyle='--', color="black")
plt.title('Funcion de onda y Densidad de Probabilidad', fontsize=30)
str3=r"$n = "+str(n)+r"$"
ax.text(1.1*L,np.sqrt(4.0/L), r"$n = "+str(n)+r"$", fontsize=25, color="black")
plt.legend(bbox_to_anchor=(0.73, 0.95), loc=2, borderaxespad=0.)

# Mostrar los gráficos 
plt.show()


# In[17]:


### import matplotlib.pyplot as plt
import numpy as np

# Leyendo las distancias de la caja, asegurandose que no sean mayores a 20 A
L = 100.0
while(L>20.0):
    L1 = float(input("Para comparar las funciones de onda en dos cajas de longitudes diferentes, escriba el valor de L en la primera caja\n(con límite de 20 Angstroms) = "))
    L2 = float(input("Escriba el valor de L de la segunda caja (no más de 20 Angstroms) = "))
    L = max(L1,L2)
    if(L>20.0):
        print ("Las longitudes no deben ser mayores a 20 A. Por favor escriba nuevamente las longitudes.\n")

# Gráficos de la Funcion de Onda y densidad de Probabilidad 
plt.rcParams.update({'font.size': 18, 'font.family': 'STIXGeneral', 'mathtext.fontset': 'stix'})
fig, ax = plt.subplots(figsize=(12,6))
ax.spines['right'].set_color('none')
ax.xaxis.tick_bottom()
ax.spines['left'].set_color('none')
ax.axes.get_yaxis().set_visible(False)
ax.spines['top'].set_color('none')
val = 1.1*max(L1,L2)
X1 = np.linspace(0.0, L1, 900,endpoint=True)
X2 = np.linspace(0.0, L2, 900,endpoint=True)
ax.axis([-0.5*val,1.5*val,-np.sqrt(2.0/L),3*np.sqrt(2.0/L)])
ax.set_xlabel(r'$X$ [$\AA$]')
strA="$\psi_n$"
strB="$|\psi_n|^2$"
ax.text(-0.12*val, 0.0, strA, rotation='vertical', fontsize=30, color="black")
ax.text(-0.12*val, np.sqrt(4.0/L), strB, rotation='vertical', fontsize=30, color="black")
str1=r"$L = "+str(L1)+r"$ A"
str2=r"$L = "+str(L2)+r"$ A"
ax.plot(X1,psi(X1,n,L1)*np.sqrt(L1/L), color="red", label=str1, linewidth=2.8)
ax.plot(X2,psi(X2,n,L2)*np.sqrt(L2/L), color="blue", label=str2, linewidth=2.8)
ax.plot(X1,psi(X1,n,L1)*psi(X1,n,L1)*(L1/L) + np.sqrt(4.0/L), color="red", linewidth=2.8)
ax.plot(X2,psi(X2,n,L2)*psi(X2,n,L2)*(L2/L) + np.sqrt(4.0/L), color="blue", linewidth=2.8)
ax.margins(0.00)
ax.legend(loc=9)
str2="$V = +\infty$"
ax.text(-0.3*val, 0.5*np.sqrt(2.0/L), str2, rotation='vertical', fontsize=25, color="black")
ax.vlines(0.0, -np.sqrt(2.0/L), 2.5*np.sqrt(2.0/L), linewidth=4.8, color="red")
ax.vlines(L1, -np.sqrt(2.0/L), 2.5*np.sqrt(2.0/L), linewidth=4.8, color="red")
ax.vlines(0.0, -np.sqrt(2.0/L), 2.5*np.sqrt(2.0/L), linewidth=4.8, color="blue")
ax.vlines(L2, -np.sqrt(2.0/L), 2.5*np.sqrt(2.0/L), linewidth=4.8, color="blue")
ax.hlines(0.0, 0.0, L, linewidth=1.8, linestyle='--', color="black")
ax.hlines(np.sqrt(4.0/L), 0.0, L, linewidth=1.8, linestyle='--', color="black")
plt.title('Funcion de onda y Densidad de Probabilidad', fontsize=30)
str3=r"$n = "+str(n)+r"$"
ax.text(1.1*L,np.sqrt(4.0/L), r"$n = "+str(n)+r"$", fontsize=25, color="black")
plt.legend(bbox_to_anchor=(0.73, 0.95), loc=2, borderaxespad=0.)

# Mostrar los gráficos 
plt.show()


# 
# # Ahora vamos a comparar el distanciamiento de los niveles de energía a medida que aumentamos la longitud de la caja
# 
# Observe que ocurre con el distanciamiento de los niveles de energía y asocie este fenómeno al límite clásico. Puede ingresar tamaños no enteros, pero su grafica puede verse limitada con valores mayores a 4 Å. ¿Puede explicar este fenómeno?

# In[18]:


### import matplotlib.pyplot as plt
#Parámetros de la ecuacion 

h=6.62607e-34    #CONSTANTE DE PLANK
me=9.1093837e-31  # MASA DEL ELECTRON 
# (h**2 / (me*8))* (1e10)**2 *6.242e+18  #CONVERSION PARA ELECTRONVOLTS DESDE A

# definimos las funciones para la energia

def En(n,L,m): return (h**2 / (m*8))* (1e10)**2 *6.242e+18*((float(n)/L)**2)

# Leyendo las variables para el usuario
L1 = float(input("Para ver como los niveles de energia cambian con la longitud en tres cajas, indique el valor de L en la primera caja\n(in Angstroms) = "))
nmax1 = int(input("Numero de niveles en la primera caja = "))
L2 = float(input("Longitud L de la segunda caja (en Angstroms) = "))
nmax2 = int(input("Número de niveles en la segunda caja = "))
L3 = float(input("Longitud L de la tercera caja (en Angstroms) = "))
nmax3 = int(input("Numero de niveles en la tercera caja = "))

# Generando el gráfico
plt.rcParams.update({'font.size': 20, 'font.family': 'STIXGeneral', 'mathtext.fontset': 'stix'})
fig, ax = plt.subplots(figsize=(5,12))
ax.spines['right'].set_color('none')
ax.yaxis.tick_left()
ax.spines['bottom'].set_color('none')
ax.axes.get_xaxis().set_visible(False)
ax.spines['top'].set_color('none')
val = 1.1*max(En(nmax1,L1,me),En(nmax2,L2,me),En(nmax3,L3,me))
val2= 1.1*max(L1,L2,L3)
ax.axis([0.0,52,0.0,val])
ax.set_ylabel(r'$E_n$ (eV)')
for n in range(1,nmax1+1):
    str1="$n = "+str(n)+r"$, $E_{"+str(n)+r"} = %.1f$ eV"%(En(n,L1,me))
    ax.text(1.0, En(n,L1,me)+0.01*val, str1, fontsize=12, color="green")
    ax.hlines(En(n,L1,me), 1, 15, linewidth=2, color="green")
for n in range(1,nmax2+1):
    str1="$n = "+str(n)+r"$, $E_{"+str(n)+r"} = %.1f$ eV"%(En(n,L2,me))
    ax.text(19.0, En(n,L2,me)+0.01*val, str1, fontsize=12, color="blue")
    ax.hlines(En(n,L2,me), 19.0, 33.0, linewidth=1.8, color="blue")
str1=r"$L = "+str(L1)+r"$ A"
for n in range(1,nmax3+1):
    str1="$n = "+str(n)+r"$, $E_{"+str(n)+r"} = %.1f$ eV"%(En(n,L3,me))
    ax.text(37.0, En(n,L3,me)+0.01*val, str1, fontsize=12, color="purple")
    ax.hlines(En(n,L3,me), 37.0, 52.0, linewidth=2, color="purple")
str1=r"$L = "+str(L1)+r"$ A"
plt.title("Niveles de energía en la partícula con masa m = $m_{electron}$ \n ", fontsize=30)
str1=r"$L = "+str(L1)+r"$ A"
str2=r"$L = "+str(L2)+r"$ A"
str3=r"$L = "+str(L3)+r"$ A"
ax.text(3,val, str1, fontsize=20, color="green")
ax.text(21,val, str2, fontsize=20, color="blue")
ax.text(40,val, str3, fontsize=20, color="purple")
# Ploteando los gráficos
plt.show()


# 
# # Ahora combinamos los niveles de energia con la funcion de onda y la longitud de la caja 
# Puede probar con distintas longitudes y la misma cantidad de niveles, tal como lo comprobó con la energía.

# In[19]:


import matplotlib.pyplot as plt
import numpy as np

# Here the users inputs the value of L
L = float(input("Escriba la distancia L (in Angstroms) = "))
nmax = int(input("Escriba el máximo valor de n para graficar = "))

# Grafico de la Funcion de Onda
fig, ax = plt.subplots(figsize=(12,9))
ax.spines['right'].set_color('none')
ax.xaxis.tick_bottom()
ax.spines['left'].set_color('none')
ax.axes.get_yaxis().set_visible(False)
ax.spines['top'].set_color('none')
X3 = np.linspace(0.0, L, 900,endpoint=True)
Emax = En(nmax,L,me)
amp = (En(2,L,me)-En(1,L,me)) *0.9
Etop = (Emax+amp)*1.1
ax.axis([-0.5*L,1.5*L,0.0,Etop])
ax.set_xlabel(r'$X$ [$\AA$]')

for n in range(1,nmax+1):
    ax.hlines(En(n,L,me), 0.0, L, linewidth=1.5, color="black")
    str1="$n = "+str(n)+r"$, $E_{"+str(n)+r"} = %.3f$ eV"%(En(n,L,me))
    ax.text(1.03*L, En(n,L,me), str1, fontsize=16, color="black")
    ax.plot(X3,En(n,L,me)+amp*np.sqrt(L/2.0)*psi(X3,n,L), color="red", label="", linewidth=2.8)
ax.margins(0.00)
ax.vlines(0.0, 0.0, Etop, linewidth=4.8, color="blue")
ax.vlines(L, 0.0, Etop, linewidth=4.8, color="blue")
ax.hlines(0.0, 0.0, L, linewidth=4.8, color="blue")
plt.title('$\Psi_n$', fontsize=25)
plt.legend(bbox_to_anchor=(0.8, 1), loc=2, borderaxespad=0.)
str2="$V = +\infty$"
ax.text(-0.15*L, 0.6*Emax, str2, rotation='vertical', fontsize=25, color="black")

# Densidad de Probabilidad
fig, ax = plt.subplots(figsize=(12,9))
ax.spines['right'].set_color('none')
ax.xaxis.tick_bottom()
ax.spines['left'].set_color('none')
ax.axes.get_yaxis().set_visible(False)
ax.spines['top'].set_color('none')
X3 = np.linspace(0.0, L, 900,endpoint=True)
Emax = En(nmax,L,me)
ax.axis([-0.5*L,1.5*L,0.0,Etop])
ax.set_xlabel(r'$X$ [$\AA$]')
for n in range(1,nmax+1):
    ax.hlines(En(n,L,me), 0.0, L, linewidth=1.8, linestyle='--', color="black")
    str1="$n = "+str(n)+r"$, $E_{"+str(n)+r"} = %.3f$ eV"%(En(n,L,me))
    ax.text(1.03*L, En(n,L,me), str1, fontsize=16, color="black")
    ax.plot(X3,En(n,L,me)+ amp*(np.sqrt(L/2.0)*psi(X3,n,L))**2, color="red", label="", linewidth=2.8)
ax.margins(0.00)
ax.vlines(0.0, 0.0, Etop, linewidth=4.8, color="blue")
ax.vlines(L, 0.0, Etop, linewidth=4.8, color="blue")
ax.hlines(0.0, 0.0, L, linewidth=4.8, color="blue")
plt.title('$|\Psi_n|^2$', fontsize=25)
plt.legend(bbox_to_anchor=(0.8, 1), loc=2, borderaxespad=0.)
str2="$V = +\infty$"
ax.text(-0.15*L, 0.6*Emax, str2, rotation='vertical', fontsize=25, color="black")

# Show the plots on the screen once the code reaches this point
plt.show()


# In[ ]:





# In[ ]:




