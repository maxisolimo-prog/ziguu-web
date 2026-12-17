# Política espec?fica de Ziguu Soft para Meta

Fecha de revisión: 17/12/2026.
Página: privacidad-meta.html.
Destino: https://ziguu.com/privacidad-meta.html

## Confirmaciones del titular antes de publicar

- Nombre comercial Ziguu Soft; titular Maximiliano Solimo, actividad unipersonal en Argentina.
- El titular confirmó expresamente: República de Siria 641, CP 5000, Córdoba Capital,
  provincia de Córdoba, Argentina. No se traslad? el domicilio de otra sociedad por suposici?n.
- info@ziguu.com figura en el sitio y el repositorio. El titular confirmó que se monitorea
  y que las solicitudes de acceso, rectificación y supresión se atienden manualmente.
- El titular confirmó que no existe un plazo automático uniforme de borrado para mensajes,
  archivos y respaldos y que intervienen Meta y proveedores configurados para cada servicio,
  con posible tratamiento fuera de Argentina.
- Autoriz? subir al repositorio y desplegar una vez lista. Despu?s de esas confirmaciones
  se retiraron el aviso de borrador y los marcadores. No se atribuye aprobaci?n de la app
  como Tech Provider ni se inventan contratos firmados, certificaciones, plazos fijos o
  purgas automáticas. La verificaci?n del negocio no equivale a aprobar la aplicación.

## Archivos del cambio

- Nuevo privacidad-meta.html: 15 secciones, identidad de Ziguu Soft, canal manual de derechos,
  ?ndice accesible, estilos del sitio y metadatos SEO/JSON-LD.
- Nuevo docs/privacidad-meta-revision.md: confirmaciones, l?mites y despliegue.
- sitemap.xml: una entrada nueva; conserva las anteriores.

No se modifica la política existente, la identidad fiscal de otras p?ginas, APIs, bases
de datos, funcionalidades ni Meta. Mientras se trabajaba, el PR #14 de main (5447473)
retir? bases.html y sus enlaces. Este cambio se actualiz? a ese main: no borra ni
reintroduce el archivo ni enlaza el documento retirado.

## Evidencia técnica

- HTTPS del sitio y aplicación; autenticaci?n, permisos, separaci?n por organizaci?n
  y contrase?as con hash: comprobados por HTTPS y lectura del código existente.
- El webhook admite n?meros, identificadores, estados, respuestas y archivos seg?n las
  funciones habilitadas. El registro saliente conserva tel?fono, wamid, emisor, plantilla,
  estado y fechas. No se afirma acceso a toda la agenda ni archivo completo de chats.
- Esta p?gina no a?ade GA ni p?xeles. La home existente conserva GA4. Se mantienen Inter
  y Space Grotesk desde Google Fonts y se informa esa conexi?n.
- Se describe atención manual por correo, no un callback de eliminación ni un portal
  automático. Los plazos de diez d?as corridos y cinco d?as h?biles son legales, no un SLA.
- La p?gina tiene CSS m?vil, salto al contenido, foco visible, encabezados sem?nticos,
  ?ndice nativo y contenido legible sin ejecutar JavaScript.
- Computer Use detuvo la revisión en Firefox porque ese navegador no admite la aplicación
  de su política de URLs. No se us? otro automatizador para eludirla. No se afirma una
  comprobación visual m?vil real.

## Informaci?n operativa a mantener documentada

La confirmaci?n general del titular no acredita documentos no revisados. Siguen pendientes
de documentaci?n interna y asesoramiento jurídico, sin atribuirlos como implementados:

1. Inventario por servicio de proveedores efectivos, datos recibidos, pa?ses y subencargados.
2. Acuerdos y mecanismos de transferencia internacional aplicables a cada proveedor:
   no se verific? la firma de cl?usulas espec?ficas y el texto no la afirma.
3. Calendario detallado de conservación por categor?a y tratamiento de respaldos;
   no inventar plazos para completar esa documentaci?n.
4. Trazabilidad de solicitudes y seguimiento de las obligaciones legales.
5. Coherencia de cada contrato y servicio con su responsable. La p?gina espec?fica
   no sustituye documentos que identifiquen a otra persona.

La publicaci?n no certifica por s? misma cumplimiento integral ni garantiza aprobaci?n de Meta.

## Fuentes oficiales consultadas

- Ley 25.326 actualizada:
  https://www.argentina.gob.ar/normativa/nacional/64790/actualizacion
- Decreto 1558/2001:
  https://www.argentina.gob.ar/normativa/nacional/70368/actualizacion
- AAIP, derechos y plazos:
  https://www.argentina.gob.ar/aaip/politica-de-privacidad-de-la-aaip
- AAIP, actualizaci?n de cl?usulas para transferencias (27/11/2026):
  https://www.argentina.gob.ar/node/522723
  La Resoluci?n 188/2026 se suma a los modelos de 2023; citarla no acredita su firma.
- WhatsApp Business Messaging Policy:
  https://business.whatsapp.com/policy
- WhatsApp Business Data Processing Terms:
  https://www.whatsapp.com/legal/business-data-processing-terms
- Meta, solicitudes de eliminación:
  https://developers.facebook.com/documentation/development/create-an-app/app-dashboard/data-deletion-callback

## Despliegue controlado

El sitio es est?tico: no requiere npm, Angular ni compilaci?n. El vhost actual de ziguu.com
sirve /home/ubuntu/apps/ziguu-web y admite la nueva URL .html sin cambios de Nginx ni
reinicios de API. GitHub API devolvi? cero workflows y runs en ziguu-web al revisarlo:
no se debe inventar ni disparar una Action de otro proyecto.

1. Validar HTML, enlaces, metadatos y ausencia de marcadores pendientes.
2. Subir a maxisolimo-prog/ziguu-web mediante la rama legal/privacidad-meta y llevar
   ?nicamente estos archivos a main, conservando los cambios ajenos.
3. Respaldar el sitemap del hosting. Instalar sólo privacidad-meta.html y su entrada
   nueva en sitemap.xml, mediante temporales y rename en el mismo directorio.
4. Forzar 0644 despu?s de crear cada temporal, aun con umask restrictiva. No modificar
   secretos, las otras p?ginas ni sus permisos. El directorio p?blico ya existe.
5. Verificar an?nimamente HTTPS v?lido, 200, text/html, URL final exacta, cuerpo y recursos.
   No dar por publicado un archivo por el solo hecho de existir localmente o en GitHub.
6. Confirmar que /privacidad/ conserva su cuerpo y que las aplicaciones siguen sanas,
   sin modificarlas ni reiniciarlas. No modificar Meta.
7. Para revertir, retirar sólo la p?gina nueva y su entrada de sitemap, o restaurar
   el respaldo correspondiente; nunca sustituir la política anterior.

Comprobaci?n inicial: home HTTPS 200, política anterior 200 y /privacidad.html redirige
a /privacidad/; la nueva URL inicialmente devolv?a 404. Registrar el 200 final tras desplegar.
