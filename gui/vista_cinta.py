import ttkbootstrap as ttk 
from ttkbootstrap .constants import *
from backend .cinta import Cinta 

class VistaGenerarCinta (ttk .Frame ):
    def __init__ (self ,parent ):
        super ().__init__ (parent )
        self .pack (fill =BOTH ,expand =True )
        self .cinta =Cinta ()
        self ._construir_interfaz ()

    def _construir_interfaz (self ):

        ttk .Label (
        self ,
        text ="🎲 Generar nueva cinta aleatoria",
        font =("Segoe UI",18 ,"bold"),
        bootstyle ="dark",
        foreground ="#00FFFF"
        ).pack (pady =15 )


        frame_longitud =ttk .Frame (self )
        frame_longitud .pack (pady =10 )

        ttk .Label (
        frame_longitud ,
        text ="Longitud de la cinta:",
        font =("Segoe UI",12 ,"bold"),
        foreground ="#00FFFF"
        ).pack (side =LEFT ,padx =6 )

        self .var_longitud =ttk .IntVar (value =50 )
        ttk .Spinbox (
        frame_longitud ,
        from_ =10 ,to =200 ,
        textvariable =self .var_longitud ,
        width =8 ,
        bootstyle ="secondary"
        ).pack (side =LEFT ,padx =6 )


        ttk .Button (
        self ,
        text ="Generar Cinta",
        bootstyle ="success-outline",
        width =20 ,
        command =self ._generar_cinta 
        ).pack (pady =10 )


        self .text_area =ttk .Text (
        self ,
        height =6 ,
        width =100 ,
        wrap ="word",
        font =("Consolas",12 ),
        foreground ="#FFFFFF",
        background ="#2B0A4A",
        borderwidth =1 ,
        relief ="solid"
        )
        self .text_area .pack (pady =25 )
        self .text_area .configure (state ="disabled")


        self .lbl_estado =ttk .Label (
        self ,
        text ="",
        bootstyle ="info",
        foreground ="#39FF14"
        )
        self .lbl_estado .pack (pady =5 )

    def _generar_cinta (self ):
        longitud =self .var_longitud .get ()
        self .cinta .generar_aleatoria (longitud )


        texto_cinta ="".join (self .cinta .celdas )
        self .text_area .configure (state ="normal")
        self .text_area .delete ("1.0","end")
        self .text_area .insert ("1.0",texto_cinta )
        self .text_area .configure (state ="disabled")


        self .lbl_estado .config (
        text =f"💾 Cinta generada y guardada ({self .cinta .longitud } símbolos)."
        )
