import ttkbootstrap as ttk 
from ttkbootstrap .constants import *
from tkinter import filedialog ,messagebox 
from backend .cinta import Cinta 


class VistaLeerCinta (ttk .Frame ):
    def __init__ (self ,parent ,cinta_compartida ,app ):
        super ().__init__ (parent )
        self .app =app 
        self .pack (fill =BOTH ,expand =True )
        self .cinta =cinta_compartida 
        self ._construir_interfaz ()

    def _construir_interfaz (self ):

        ttk .Label (
        self ,
        text ="📂 Leer cinta desde archivo",
        font =("Segoe UI",18 ,"bold"),
        bootstyle ="dark",
        foreground ="#00FFFF"
        ).pack (pady =15 )


        ttk .Button (
        self ,
        text ="Seleccionar archivo",
        width =24 ,
        bootstyle ="info-outline",
        command =self ._seleccionar_archivo 
        ).pack (pady =10 )


        self .texto_preview =ttk .Text (
        self ,
        height =6 ,
        width =100 ,
        font =("Consolas",12 ),
        wrap ="word"
        )
        self .texto_preview .pack (pady =10 )


        self .lbl_estado =ttk .Label (
        self ,
        text ="",
        bootstyle ="info",
        foreground ="#39FF14"
        )
        self .lbl_estado .pack (pady =8 )




    def _seleccionar_archivo (self ):
        ruta =filedialog .askopenfilename (
        title ="Seleccionar archivo de cinta",
        filetypes =[("Archivos de texto","*.txt"),("Todos los archivos","*.*")]
        )

        if not ruta :
            return 

        try :
            self ._leer_cinta (ruta )
            self .lbl_estado .config (
            text =f"✅ Cinta cargada correctamente desde: {ruta }"
            )
        except Exception as e :
            messagebox .showerror ("Error",f"No se pudo leer la cinta:\n{e }")

        self .app .cinta_original =self .cinta .celdas .copy ()


    def _leer_cinta (self ,ruta ):
        self .cinta .ruta_archivo =ruta 
        self .cinta .leer_desde_archivo ()


        self .texto_preview .delete ("1.0","end")
        contenido ="".join (self .cinta .celdas )


        if len (contenido )>500 :
            contenido =contenido [:500 ]+" ..."

        self .texto_preview .insert ("1.0",contenido )


        self .lbl_estado .config (
        text =f"💾 Cinta cargada ({len (self .cinta .celdas )} símbolos)."
        )
