from PySide2.QtWidgets import QMainWindow, QFileDialog, QTableWidgetItem, QMessageBox, QGraphicsScene
from PySide2.QtCore import Slot
from algoritmos import get_puntos, puntos_mas_cercanos
from PySide2.QtGui import QPen, QColor, QTransform
from ui_mainwindow import Ui_MainWindow
from cons import Cons
from particula import Particula
from random import randint
from pprint import pprint
import heapq
from math import sqrt



class MainWindow(QMainWindow):
    def __init__(self): #Reservar la memoria para la ventana
        super(MainWindow, self).__init__() #llamamos al constructor de QMainWondow
        #lo anterior es una clase 'Hija'

        self.cons = Cons()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.agregar_final_pushButton.clicked.connect(self.click_agregar_final)
        self.ui.agregar_inicio_pushButton.clicked.connect(self.click_agregar_inicio)
        self.ui.mostrar_pushButton.clicked.connect(self.click_mostrar)

        self.ui.mostrar_tabla_pushButton.clicked.connect(self.mostrar_tabla)
        self.ui.buscar_pushButton.clicked.connect(self.buscar_id)

        self.ui.actionAbrir.triggered.connect(self.action_Abrir_Archivo)
        self.ui.actionGuardar.triggered.connect(self.action_Guardar_Archivo)

        self.ui.dibujar_pushButton.clicked.connect(self.dibujar)
        self.ui.limpiar_pushButton.clicked.connect(self.limpiar)

        self.scene = QGraphicsScene()
        self.ui.graphicsView.setScene(self.scene)

        self.ui.ordenarID_pushButton.clicked.connect(self.ordenarID)
        self.ui.ordenarDistancia_pushButton.clicked.connect(self.ordenar_Distancia)
        self.ui.ordenarVelocidad_pushButton.clicked.connect(self.ordenar_Velocidad)

        self.ui.spinBox_puntos.valueChanged[int].connect(self.spinBox_puntos)
        self.ui.horizontalSlider.valueChanged[int].connect(self.slider_puntos)
        self.ui.actionPuntos.triggered.connect(self.dibujar_puntos)
        self.ui.actionPuntos_Cercanos.triggered.connect(self.mostrar_puntos_cercanos)
        self.ui.actionPrim.triggered.connect(self.Prim)
        self.ui.actionKruskal.triggered.connect(self.Kruskal)

    @Slot() #Ascendente Sort.
    def ordenarID(self):
        lista_particulas = self.cons.get_lista()  # Obtén la lista
        lista_particulas.sort(key=lambda particula: particula.id)  # Ordena la lista por ID
        self.mostrar_tabla()  # Actualiza la tabla

    
    @Slot() #descendente Sort.
    def ordenar_Distancia(self):
        lista_particulas = self.cons.get_lista()  # Obtén la lista
        lista_particulas.sort(key=lambda particula: particula.distancia, reverse=True)  # Ordena la lista por distancia en orden descendente
        self.mostrar_tabla()


    @Slot() #Ascendente Sort.
    def ordenar_Velocidad(self):
        lista_particulas = self.cons.get_lista()  # Obtén la lista
        lista_particulas.sort(key=lambda particula: particula.velocidad)  # Ordena la lista por velocidad
        self.mostrar_tabla()  # Actualiza la tabla


    @Slot()
    def Kruskal(self):
        # Paso 1: Generar los puntos (si no se han generado aún)
        if not hasattr(self, 'puntos') or not self.puntos:
            self.puntos = get_puntos(self.ui.spinBox_puntos.value())  # Generamos puntos si no existen aún

        # Paso 2: Ejecutar el algoritmo de Kruskal
        mst_edges = self.algoritmo_kruskal(self.puntos)

        # Paso 3: Limpiar la escena para redibujar
        self.scene.clear()

        # Paso 4: Dibujar los puntos
        for punto in self.puntos:
            x, y = punto
            self.scene.addEllipse(x - 3, y - 3, 6, 6, QPen(QColor("black")), QColor("red"))

        # Paso 5: Dibujar las conexiones (aristas del MST)
        for origen, destino, distancia in mst_edges:
            self.scene.addLine(origen[0], origen[1], destino[0], destino[1], QPen(QColor("green")))

    def algoritmo_kruskal(self, puntos):
        """ Implementa el algoritmo de Kruskal para obtener el MST. """
        n = len(puntos)
        if n == 0:
            return []

        # Crear una lista de todas las aristas con sus distancias
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                distancia = self.distancia_euclidiana(puntos[i], puntos[j])
                edges.append((distancia, i, j))

        # Ordenar las aristas por distancia
        edges.sort()

        # Implementar Union-Find para el manejo de componentes
        parent = list(range(n))
        rank = [0] * n

        def find(u):
            if parent[u] != u:
                parent[u] = find(parent[u])
            return parent[u]

        def union(u, v):
            root_u = find(u)
            root_v = find(v)
            if root_u != root_v:
                if rank[root_u] > rank[root_v]:
                    parent[root_v] = root_u
                elif rank[root_u] < rank[root_v]:
                    parent[root_u] = root_v
                else:
                    parent[root_v] = root_u
                    rank[root_u] += 1

        # Construir el MST usando Kruskal
        mst = []
        for distancia, u, v in edges:
            if find(u) != find(v):  # Evitar ciclos
                union(u, v)
                mst.append((puntos[u], puntos[v], distancia))

        return mst




    @Slot()
    def Prim(self):
                # Paso 1: Generar los puntos (si no se han generado aún)
        if not hasattr(self, 'puntos') or not self.puntos:
            self.puntos = get_puntos(self.ui.spinBox_puntos.value())  # Generamos puntos si no existen aún

        # Paso 2: Ejecutar el algoritmo de Prim
        mst_edges = self.algoritmo_prim(self.puntos)
        
        # Paso 3: Limpiar la escena para redibujar
        self.scene.clear()

        # Paso 4: Dibujar los puntos
        for punto in self.puntos:
            x, y = punto
            self.scene.addEllipse(x - 3, y - 3, 6, 6, QPen(QColor("black")), QColor("red"))

        # Paso 5: Dibujar las conexiones (aristas del MST)
        for origen, destino, distancia in mst_edges:
            self.scene.addLine(origen[0], origen[1], destino[0], destino[1], QPen(QColor("blue")))

    def algoritmo_prim(self, puntos):
        """ Implementa el algoritmo de Prim para obtener el MST. """
        n = len(puntos)
        if n == 0:
            return []

        # Inicializamos el MST y la cola de prioridad (min-heap)
        mst = []
        pq = []
        visited = [False] * n  # Mantiene el seguimiento de los puntos visitados

        # Comenzamos desde el primer punto
        heapq.heappush(pq, (0, 0, -1))  # (distancia, punto_origen, punto_destino)

        while pq:
            dist, u, v = heapq.heappop(pq)
            if visited[u]:
                continue

            # Marcamos el punto como visitado
            visited[u] = True

            # Si no es el primer punto, agregamos la arista al MST
            if v != -1:
                mst.append((puntos[u], puntos[v], dist))

            # Añadimos las conexiones desde 'u' a los demás puntos
            for w in range(n):
                if not visited[w]:
                    distancia = self.distancia_euclidiana(puntos[u], puntos[w])
                    heapq.heappush(pq, (distancia, w, u))

        return mst

    def distancia_euclidiana(self, punto1, punto2):
        """ Calcula la distancia euclidiana entre dos puntos. """
        x1, y1 = punto1
        x2, y2 = punto2
        return sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
       

    @Slot()
    def mostrar_puntos_cercanos(self):
        resultado = puntos_mas_cercanos(self.puntos)
        pprint(resultado) 
        for punto1, punto2 in resultado:
            x1 = punto1[0]
            y1 = punto1[1]
            x2 = punto2[0]
            y2 = punto2[1]
            
            self.scene.addLine(x1, y1, x2, y2)


    @Slot()
    def dibujar_puntos(self):
        self.puntos = get_puntos(self.ui.spinBox_puntos.value())
        pprint(self.puntos)

        for punto in self.puntos:
            x = punto[0]
            y = punto[1]
            self.scene.addEllipse(x, y, 6, 6)

    @Slot(int)
    def spinBox_puntos(self, x):
        #print(x)
        self.ui.horizontalSlider.setValue(x)


    @Slot(int)
    def slider_puntos(self, x):
        #print(x)
        self.ui.spinBox_puntos.setValue(x)



    @Slot()
    def dibujar(self):
        pen = QPen()
        pen.setWidth(2)

        for particula in self.cons:
            r = particula.red
            g = particula.green
            b = particula.blue

            color = QColor(r, g, b)
            pen.setColor(color)

            origenx = int(particula.origen_x)
            origeny = int(particula.origen_y)
            destinox = int(particula.destino_x)
            destinoy = int(particula.destino_y)

            self.scene.addEllipse(origenx, origeny, 6, 6, pen)
            self.scene.addEllipse(destinox, destinoy, 6, 6, pen)
            self. scene.addLine(origenx+3, origeny+3, destinox+3, destinoy+3, pen)

    def wheelEvent(self, event):
        print(event.delta())
        if event.delta() > 0:
            self.ui.graphicsView.scale(1.2, 1.2)
        else:
            self.ui.graphicsView.scale(0.8, 0.8)

    @Slot()
    def limpiar(self):
        print('limpiar')
        self.scene.clear()


    @Slot()
    def buscar_id(self):
        id = self.ui.buscar_lineEdit.text()

        encontrado = False
        for particula in self.cons:
            if id == particula.id:
                self.ui.tabla.clear()
                self.ui.tabla.setRowCount(1)

                id_widget = QTableWidgetItem(particula.id)
                origenx_widget = QTableWidgetItem(str(particula.origen_x))
                origeny_widget = QTableWidgetItem(str(particula.origen_y))
                destinox_widget = QTableWidgetItem(str(particula.destino_x))
                destinoy_widget = QTableWidgetItem(str(particula.destino_y))
                velocidad_widget = QTableWidgetItem(str(particula.velocidad))
                red_widget = QTableWidgetItem(str(particula.red))
                green_widget = QTableWidgetItem(str(particula.green))
                blue_widget = QTableWidgetItem(str(particula.blue))
                distancia_widget = QTableWidgetItem(str(particula.distancia))

                self.ui.tabla.setItem(0, 0, id_widget)
                self.ui.tabla.setItem(0, 1, origenx_widget)
                self.ui.tabla.setItem(0, 2, origeny_widget)
                self.ui.tabla.setItem(0, 3, destinox_widget)
                self.ui.tabla.setItem(0, 4, destinoy_widget)
                self.ui.tabla.setItem(0, 5, velocidad_widget)
                self.ui.tabla.setItem(0, 6, red_widget)
                self.ui.tabla.setItem(0, 7, green_widget)
                self.ui.tabla.setItem(0, 8, blue_widget)
                self.ui.tabla.setItem(0, 9, distancia_widget)

                encontrado = True
                return
            
        if not encontrado:
            QMessageBox.warning(
                self,
                "Atencion",
                f'La particula con el idenrificador "(id) no fue encontrado'
            )


    @Slot()
    def mostrar_tabla(self):
        self.ui.tabla.setColumnCount(10)
        headers = ["ID", "Origen x", "Origen y", "Destino x", "Destino y", "Velocidad", "Red", "Green", "Blue", "Distancia"]
        self.ui.tabla.setHorizontalHeaderLabels(headers)

        self.ui.tabla.setRowCount(len(self.cons))

        row = 0

        for particula in self.cons:
            id_widget = QTableWidgetItem(particula.id)
            origenx_widget = QTableWidgetItem(str(particula.origen_x))
            origeny_widget = QTableWidgetItem(str(particula.origen_y))
            destinox_widget = QTableWidgetItem(str(particula.destino_x))
            destinoy_widget = QTableWidgetItem(str(particula.destino_y))
            velocidad_widget = QTableWidgetItem(str(particula.velocidad))
            red_widget = QTableWidgetItem(str(particula.red))
            green_widget = QTableWidgetItem(str(particula.green))
            blue_widget = QTableWidgetItem(str(particula.blue))
            distancia_widget = QTableWidgetItem(str(particula.distancia))

            self.ui.tabla.setItem(row, 0, id_widget)
            self.ui.tabla.setItem(row, 1, origenx_widget)
            self.ui.tabla.setItem(row, 2, origeny_widget)
            self.ui.tabla.setItem(row, 3, destinox_widget)
            self.ui.tabla.setItem(row, 4, destinoy_widget)
            self.ui.tabla.setItem(row, 5, velocidad_widget)
            self.ui.tabla.setItem(row, 6, red_widget)
            self.ui.tabla.setItem(row, 7, green_widget)
            self.ui.tabla.setItem(row, 8, blue_widget)
            self.ui.tabla.setItem(row, 9, distancia_widget)

            row += 1


    @Slot()
    def action_Abrir_Archivo(self):
        ubicacion = QFileDialog.getOpenFileName(
            self,
            'Abrir Archivo',
            '.',
            'JSON (*.json)'
        )[0]
        self.cons.abrir(ubicacion)

    @Slot()
    def action_Guardar_Archivo(self):
        #print("Guardar_Archivo")
        ubicacion = QFileDialog.getSaveFileName(
            self,
            'Guardar Archivo',
            '.',
            'JSON(*.json)'
        )[0]
        print(ubicacion)
        if self.cons.guardar(ubicacion):
            QMessageBox.information(
                self,
                "Exito",
                "Se pudo crear el archivo" + ubicacion
            )
        else:
            QMessageBox.information(
                self,
                "Error",
                "No se puede crear el archivo" + ubicacion
            )
        
    @Slot()
    def click_agregar_final(self):
       # print('click')
        id = self.ui.id_lineEdit.text()
        origen_x = self.ui.origenx_lineEdit.text()
        origen_y = self.ui.origeny_lineEdit.text()
        destino_x = self.ui.destinox_lineEdit.text()
        destino_y = self.ui.destinoy_lineEdit.text()
        velocidad = self.ui.velocidad_lineEdit.text()
        red = self.ui.red_lineEdit.text()
        green = self.ui.green_lineEdit.text()
        blue = self.ui.blue_lineEdit.text()

        particula = Particula(id, origen_x, origen_y, destino_x, destino_y, velocidad, red, green, blue)
        self.cons.agregar_final(particula) 

        #print(id, origen, destino, peso)
        #self.ui.salida.insertPlainText(id + origen + destino + str(peso))
    
    @Slot()
    def click_agregar_inicio(self):
        id = self.ui.id_lineEdit.text()
        origen_x = self.ui.origenx_lineEdit.text()
        origen_y = self.ui.origeny_lineEdit.text()
        destino_x = self.ui.destinox_lineEdit.text()
        destino_y = self.ui.destinoy_lineEdit.text()
        velocidad = self.ui.velocidad_lineEdit.text()
        red = self.ui.red_lineEdit.text()
        green = self.ui.green_lineEdit.text()
        blue = self.ui.blue_lineEdit.text()

        particula = Particula(id, origen_x, origen_y, destino_x, destino_y, velocidad, red, green, blue)
        self.cons.agregar_inicio(particula)

    @Slot()
    def click_mostrar(self):
        self.cons.mostrar()
    
    @Slot()
    def click_mostrar(self):
        self.ui.salida.insertPlainText(str(self.cons))
        