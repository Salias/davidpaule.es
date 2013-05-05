:title: Jquery - Elementos visibles totalmente en la ventana
:tags: jquery, javascript
:category: Proyectos
:date: 2013-05-05 18:00
:author: David Paule

¿Necesitas controlar que un elemento de la página se ha mostrado al usuario completamente?
Jquery-fully-in-viewport es una función Jquery que añade esta funcionalidad mediante un nuevo
selector CSS.

.. code-block:: javascript

   (function($) {
     
       $.fullyinviewport = function(element, settings) {
       
           // Obtenemos los límites de la ventana $(window)
       
           var left = $(window).scrollLeft(),
           right = $(window).scrollLeft() + $(window).width(),
           top = $(window).scrollTop(),
           fold = $(window).height() + $(window).scrollTop();
           
           // Vemos si el elemento $(elment) está dentro de los
           // límites de la ventana
           
           return left <= $(element).offset().left && right >= 
           $(element).offset().left + $(element).width() && top <= 
           $(element).offset().top && fold >= 
           $(element).offset().top + $(element).height();
       };
   
       // Creamos el selector
   
       $.extend($.expr[':'], {
           "fully-in-viewport": function(a, i, m) {
                   return $.fullyinviewport(a, {threshold : 0});
           }
       });
   
   
   })(jQuery);

La función devolverá **True** sólo si el elemento está **completamente** dentro de los límites de la ventana.

¿Cómo usarlo?
=============

Primeramente debemos añadir en la cabecera de nuestro documento HTML el código y sus dependencias, en este caso `JQuery <http://jquery.com>`_.

.. code-block:: html

   <script src="jquery.js" type="text/javascript"></script>
   <script src="jquery-fully-in-viewport.js" type="text/javascript"></script>

**Nota:** en *jquery.js* debes colocar el path al archivo con la versión que utilices. También puedes enlazar a la `última versión <http://code.jquery.com/jquery-latest.js>`_
en los servidores de JQuery o a la `versión alojada en Google <https://developers.google.com/speed/libraries/devguide#jquery>`_.


Una vez hecho esto, ya podemos utilizar el selector en nuestro código javascript. Por ejemplo, supongamos que queremos controlar si una imagen es mostrada por completo
al usuario. Para ello introducimos la imagen en nuestro documento y le añadimos un identificador *imagen*:

.. code-block:: html
	
	<img id="imagen" src="/path/a/imagen.jpeg">


Ahora, sólo tendremos que acceder nuestra imagen en nuestro javascript mediante:

.. code-block:: javascript
	
	$("#imagen:fully-in-viewport")
   
   
* `Descárgalo <http://raw.github.com/Salias/jquery-fully-in-viewport/master/jquery-fully-in-viewport.js>`_
* `Versión Minificada <http://raw.github.com/Salias/jquery-fully-in-viewport/master/jquery-fully-in-viewport.min.js>`_
      