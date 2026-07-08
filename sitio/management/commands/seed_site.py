from datetime import date

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from sitio.models import ContentSection, HomeHero, NewsItem, PageItem, ProcessStep, Product, SitePage, SiteSettings, Stat


IMG = "sitio/img/legacy/{}"


class Command(BaseCommand):
    help = "Carga contenido inicial bilingüe para la web de Tres Ases."

    def handle(self, *args, **options):
        SiteSettings.objects.update_or_create(
            id=1,
            defaults={
                "nombre": "Tres Ases",
                "logo_estatico": IMG.format("img-tres-ases-logo.png"),
                "email": "ventas@tresases.com.ar",
                "telefono": "+54 298 000 0000",
                "whatsapp": "+54 9 298 000 0000",
                "direccion_es": "Alto Valle de Río Negro y Neuquén, Argentina",
                "direccion_en": "Upper Valley of Río Negro and Neuquén, Argentina",
                "instagram": "https://www.instagram.com/tresasesfrutas/?hl=es",
                "facebook": "https://www.facebook.com/TRES-ASES-Frutas-1472351529654355/",
                "texto_footer_es": "Productores, empacadores y exportadores de peras y manzanas argentinas.",
                "texto_footer_en": "Growers, packers and exporters of Argentine pears and apples.",
            },
        )

        heroes = {
            "es": {
                "etiqueta": "Fruta argentina para mercados exigentes",
                "titulo": "Origen, calidad y escala para llevar fruta fresca al mundo.",
                "bajada": "Una operación integrada que une producción, empaque, logística y exportación con la seriedad que esperan los compradores internacionales.",
                "cta_principal": "Contactar ventas",
                "cta_secundario": "Ver productos",
            },
            "en": {
                "etiqueta": "Argentine fruit for demanding markets",
                "titulo": "Origin, quality and scale for fresh fruit worldwide.",
                "bajada": "An integrated operation connecting production, packing, logistics and exports with the reliability international buyers expect.",
                "cta_principal": "Contact sales",
                "cta_secundario": "View products",
            },
        }
        for lang, data in heroes.items():
            HomeHero.objects.update_or_create(
                idioma=lang,
                defaults=dict(data, imagen_estatica=IMG.format("img-home-01.jpg"), activo=True),
            )

        stats = {
            "es": [("+60", "años de trayectoria"), ("2", "frutas insignia"), ("360", "control operativo"), ("Global", "destinos comerciales")],
            "en": [("+60", "years of experience"), ("2", "signature fruits"), ("360", "operational control"), ("Global", "commercial destinations")],
        }
        Stat.objects.all().delete()
        for lang, items in stats.items():
            for order, (value, label) in enumerate(items):
                Stat.objects.create(idioma=lang, valor=value, etiqueta=label, orden=order)

        sections = [
            ("es", "identity", "Identidad", "Una empresa frutícola con raíz productiva y mirada internacional.", "Tres Ases nace en una región reconocida por la calidad de sus peras y manzanas. La nueva plataforma comunica esa trayectoria con una presencia sobria, clara y preparada para clientes locales e internacionales.", "img-productores-00.jpg", 1),
            ("en", "identity", "Identity", "A fruit company with productive roots and an international outlook.", "Tres Ases comes from a region recognized for the quality of its pears and apples. The new platform presents that track record with a clear, confident presence for local and international customers.", "img-productores-00.jpg", 1),
            ("es", "production", "Producción", "Cultivo, selección y empaque bajo una misma lógica de calidad.", "Cada temporada se trabaja con foco en condición, calibre, color y consistencia. La integración permite responder mejor a programas comerciales, ventanas de cosecha y estándares de destino.", "img-empacadores-00.jpg", 2),
            ("en", "production", "Production", "Growing, selection and packing under one quality logic.", "Each season is managed with focus on condition, size, color and consistency. Integration helps support commercial programs, harvest windows and destination standards.", "img-empacadores-00.jpg", 2),
            ("es", "exports", "Exportación", "Frutos argentinos preparados para cruzar fronteras.", "La propuesta exportadora combina trazabilidad, acondicionamiento, documentación y coordinación logística para entregar fruta fresca con previsibilidad.", "img-exportacion-01.jpg", 3),
            ("en", "exports", "Exports", "Argentine fruit prepared to cross borders.", "The export proposal combines traceability, conditioning, documentation and logistics coordination to deliver fresh fruit with predictability.", "img-exportacion-01.jpg", 3),
            ("es", "domestic", "Mercado argentino", "Presencia local con la misma exigencia de calidad.", "El mercado interno es parte central de la identidad de Tres Ases: fruta fresca, confiable y bien presentada para consumidores argentinos.", "img-mercado-argentino-01.jpg", 4),
            ("en", "domestic", "Argentine market", "Local presence with the same quality standards.", "The domestic market is central to the identity of Tres Ases: fresh, reliable and well-presented fruit for Argentine consumers.", "img-mercado-argentino-01.jpg", 4),
            ("es", "health", "Vida saludable", "Fruta que acompaña hábitos simples y cotidianos.", "Manzanas, peras y frutas de estación forman parte de una alimentación fresca, práctica y natural. El sitio puede sumar recetas, notas y campañas desde el admin.", "img-vida-saludable-vida-saludable-01.jpg", 5),
            ("en", "health", "Healthy life", "Fruit for simple everyday habits.", "Apples, pears and seasonal fruit are part of fresh, practical and natural nutrition. Recipes, articles and campaigns can be managed from the admin.", "img-vida-saludable-vida-saludable-01.jpg", 5),
        ]
        for lang, kind, eyebrow, title, body, image, order in sections:
            ContentSection.objects.update_or_create(
                idioma=lang,
                tipo=kind,
                defaults={"ceja": eyebrow, "titulo": title, "cuerpo": body, "imagen_estatica": IMG.format(image), "orden": order},
            )

        Product.objects.all().delete()
        products = {
            "es": [
                ("Manzanas", "Variedades seleccionadas para programas comerciales, consumo fresco y presencia de marca.", "Enero a julio"),
                ("Peras", "Peras argentinas con foco en condición, sabor y consistencia para clientes de volumen.", "Enero a agosto"),
                ("Ciruelas", "Fruta de estación para ampliar la propuesta comercial según disponibilidad.", "Diciembre a marzo"),
                ("Duraznos", "Producto fresco para campañas de verano y mercado interno.", "Diciembre a febrero"),
                ("Otras frutas", "Una cartera flexible para oportunidades comerciales y pedidos específicos.", "Según temporada"),
                ("Programas a medida", "Coordinación de calibres, presentaciones y destinos para compradores profesionales.", "A demanda"),
            ],
            "en": [
                ("Apples", "Selected varieties for commercial programs, fresh consumption and brand presence.", "January to July"),
                ("Pears", "Argentine pears focused on condition, flavor and consistency for volume buyers.", "January to August"),
                ("Plums", "Seasonal fruit to expand the commercial offer according to availability.", "December to March"),
                ("Peaches", "Fresh product for summer campaigns and domestic market.", "December to February"),
                ("Other fruit", "A flexible portfolio for commercial opportunities and specific requests.", "Seasonal"),
                ("Tailored programs", "Coordination of sizes, presentations and destinations for professional buyers.", "On demand"),
            ],
        }
        for lang, items in products.items():
            for order, (name, description, season) in enumerate(items):
                Product.objects.create(
                    idioma=lang,
                    nombre=name,
                    descripcion=description,
                    temporada=season,
                    imagen_estatica=IMG.format("img-productos-01.jpg"),
                    orden=order,
                )

        ProcessStep.objects.all().delete()
        steps = {
            "es": [("01", "Producción", "Planificación de temporada, seguimiento de finca y cosecha en punto."), ("02", "Empaque", "Selección, acondicionamiento y presentación según destino."), ("03", "Logística", "Coordinación documental y operativa para mercado local y exportación.")],
            "en": [("01", "Growing", "Season planning, orchard follow-up and harvest timing."), ("02", "Packing", "Selection, conditioning and presentation according to destination."), ("03", "Logistics", "Documentation and operational coordination for domestic and export markets.")],
        }
        for lang, items in steps.items():
            for order, (number, title, description) in enumerate(items):
                ProcessStep.objects.create(idioma=lang, numero=number, titulo=title, descripcion=description, orden=order)

        NewsItem.objects.all().delete()
        news = {
            "es": [
                ("Temporada y disponibilidad", "Actualizá desde admin las ventanas comerciales, variedades y anuncios de temporada.", "img-recetas-recetas-01.jpg"),
                ("Fruta fresca y alimentación", "Notas para acercar la marca a consumidores, distribuidores y comunidades saludables.", "img-frutas-a-tu-salud.svg"),
                ("Exportación responsable", "Contenido institucional para reforzar trazabilidad, calidad y capacidad logística.", "img-logistica-00.jpg"),
            ],
            "en": [
                ("Season and availability", "Update commercial windows, varieties and seasonal announcements from the admin.", "img-recetas-recetas-01.jpg"),
                ("Fresh fruit and nutrition", "Articles to connect the brand with consumers, distributors and healthy communities.", "img-frutas-a-tu-salud.svg"),
                ("Responsible exports", "Institutional content to reinforce traceability, quality and logistics capacity.", "img-logistica-00.jpg"),
            ],
        }
        for lang, items in news.items():
            for order, (title, summary, image) in enumerate(items):
                NewsItem.objects.create(idioma=lang, titulo=title, resumen=summary, fecha=date(2026, 7, 8), imagen_estatica=IMG.format(image), publicado=True)

        PageItem.objects.all().delete()
        SitePage.objects.all().delete()
        pages = [
            ("es", "identidad", "Identidad", "Nuestra identidad", "Trayectoria de 60 años", "Tres Ases es una compañía horizontal, dinámica y versátil, preparada para adaptarse a las necesidades de cada cliente y a los desafíos de un mercado cambiante.", "Nacidos como productores, empacadores y comercializadores de peras, manzanas y ciruelas frescas, debido al desarrollo de una fuerte cadena comercial, hemos sumado el rol de proveedor de soluciones al sector minorista y mayorista argentino.\n\nComo importadores, distribuimos productos frescos destinados al mercado doméstico argentino. Nuestro desempeño está respaldado por el prestigio y por el know-how adquirido a lo largo de nuestra larga experiencia en la actividad.\n\nAdministración central, campos, plantas de empaque y frigoríficos están localizados en el Alto Valle de Río Negro. Esta fértil zona del noroeste de la Patagonia posee las mayores ventajas agroecológicas para fruta de carozo y pepita de la Argentina.", "img-productores-01.jpg", 1),
            ("en", "identidad", "Identity", "Our identity", "60 years of fruit know-how", "Tres Ases is a horizontal, dynamic and versatile company with experience as grower, packer, distributor and exporter of fresh fruit.", "We were born in the Upper Valley of Rio Negro, a region with exceptional agro-ecological advantages for pome and stone fruit. That productive origin supports an operation capable of adapting to customers, seasons and international markets.", "img-productores-01.jpg", 1),
            ("es", "nuestra-cosecha", "Cosecha", "Nuestra cosecha", "Produccion integrada a escala", "Gestionamos 1.100 hectareas en produccion, 3 plantas de empaque y una capacidad de frio de 1.100.000 cajas.", "Cada temporada procesa alrededor de 50.000 toneladas de fruta fresca, con un mix historico de peras, manzanas y frutas de carozo. Los campos propios y asociados son monitoreados por equipos tecnicos para sostener abastecimiento bajo estandares internacionales.", "img-empacadores-01.jpg", 2),
            ("en", "nuestra-cosecha", "Production", "Our production", "Integrated production at scale", "We manage 1,100 productive hectares, 3 packing houses and cold storage capacity for 1,100,000 boxes.", "Each season processes around 50,000 tons of fresh fruit, with a traditional mix of pears, apples and stone fruit. Owned and associated orchards are monitored by technical teams to support supply under international standards.", "img-empacadores-01.jpg", 2),
            ("es", "otras-frutas", "Otras frutas", "Otras frutas", "Una cartera flexible para completar la demanda", "Ademas de peras y manzanas, Tres Ases trabaja alternativas de importacion y abastecimiento para el mercado argentino.", "La cartera puede incluir palta, kiwi, naranjas, pomelo, uva y nueces, con origenes, presentaciones y ventanas comerciales segun disponibilidad.", "img-productos-otras-frutas.jpg", 3),
            ("en", "otras-frutas", "Other fruit", "Other fruit", "A flexible portfolio to complete demand", "Beyond pears and apples, Tres Ases works with import and supply alternatives for the Argentine market.", "The portfolio may include avocado, kiwi, oranges, grapefruit, grapes and walnuts, with origins, packs and commercial windows according to availability.", "img-productos-otras-frutas.jpg", 3),
            ("es", "exportacion", "Exportación", "Exportación", "Fruta argentina para mercados internacionales", "Nuestras marcas llegan a destinos de Europa, Rusia, Medio Oriente, norte de África, Asia y América.", "La tradición exportadora se apoya en soluciones ajustadas a cada mercado: variedades, calibres, acondicionamiento, documentación y coordinación logística.", "img-mapa-01.png", 4),
            ("en", "exportacion", "Exports", "Exports", "Argentine fruit for international markets", "Our brands reach destinations in Europe, Russia, the Middle East, North Africa, Asia and the Americas.", "The export tradition is supported by market-specific solutions: varieties, sizes, conditioning, documentation and logistics coordination.", "img-mapa-01.png", 4),
            ("es", "mercado-argentino", "Mercado argentino", "Mercado argentino e importaciones", "Presencia local durante todo el año", "Las marcas de Tres Ases llegan a supermercados, mayoristas y mercados concentradores de Argentina.", "La gestion de entrega puntual, la atencion comercial y la experiencia en comercio internacional permiten complementar la canasta de productos con importaciones de alta demanda.", "img-mercado-argentino-01.jpg", 5),
            ("en", "mercado-argentino", "Argentine market", "Argentine market and imports", "Local presence throughout the year", "Tres Ases brands reach supermarkets, wholesalers and major fresh markets in Argentina.", "Punctual delivery management, commercial attention and international trade experience help complement the product basket with high-demand imports.", "img-mercado-argentino-01.jpg", 5),
            ("es", "recetas", "Recetas", "Recetas", "Vivi la fruta", "Ideas simples para llevar manzanas, peras y frutas de estacion a la mesa cotidiana.", "La marca puede publicar recetas, preparaciones y contenidos de consumo para acercarse a familias, distribuidores y consumidores finales.", "img-recetas-recetas-01.jpg", 6),
            ("en", "recetas", "Recipes", "Recipes", "Enjoy fruit", "Simple ideas to bring apples, pears and seasonal fruit to everyday tables.", "The brand can publish recipes, preparations and consumer content to connect with families, distributors and final consumers.", "img-recetas-recetas-01.jpg", 6),
            ("es", "vida-saludable", "Vida saludable", "Vida saludable", "Frutas a tu salud", "Contenido de bienestar, alimentacion y cultura de fruta fresca.", "Una seccion pensada para sostener comunicacion de marca durante el año con notas, beneficios, eventos y novedades del sector.", "img-vida-saludable-vida-saludable-01.jpg", 7),
            ("en", "vida-saludable", "Healthy life", "Healthy life", "Fruit for your health", "Wellness, nutrition and fresh-fruit culture content.", "A section designed to keep brand communication active throughout the year with articles, benefits, events and sector news.", "img-vida-saludable-vida-saludable-01.jpg", 7),
            ("es", "contacto", "Contacto", "Contacto", "Un canal claro para cada consulta", "Oficina central en Cipolletti, Rio Negro, Argentina, con contactos por area para ventas, importaciones, administracion y recursos humanos.", "El formulario envia la consulta al panel de administracion y al correo configurado por la empresa.", "img-contacto-01.jpg", 8),
            ("en", "contacto", "Contact", "Contact", "A clear channel for every inquiry", "Head office in Cipolletti, Rio Negro, Argentina, with area contacts for sales, imports, administration and human resources.", "The form stores each inquiry in the admin panel and sends it to the company email configured for the site.", "img-contacto-01.jpg", 8),
            ("es", "trabaja-con-nosotros", "Trabaja con nosotros", "Trabaja con nosotros", "Talento para cada temporada", "Un espacio directo para recibir postulaciones y CVs desde la web.", "Cada CV queda guardado en Django admin y tambien puede enviarse por email al area configurada.", "img-nuevos-talentos.svg", 9),
            ("en", "trabaja-con-nosotros", "Careers", "Work with us", "Talent for every season", "A direct space to receive applications and resumes from the website.", "Each resume is stored in Django admin and can also be sent by email to the configured area.", "img-nuevos-talentos.svg", 9),
        ]
        created_pages = {}
        for lang, slug, menu_label, title, eyebrow, lead, body, image, order in pages:
            page = SitePage.objects.create(
                idioma=lang,
                slug=slug,
                menu_label=menu_label,
                ceja=eyebrow,
                titulo=title,
                bajada=lead,
                cuerpo=body,
                imagen_estatica=IMG.format(image),
                orden=order,
            )
            created_pages[(lang, slug)] = page

        extra_pages = [
            ("es", "marcas", "Marcas", "Arquitectura de marcas", "Un portfolio preparado para distintos mercados", "Tres Ases convive con marcas comerciales que permiten ordenar programas, destinos y presentaciones segun cada cliente.", "El sistema de marcas ayuda a comunicar origen, calidad y consistencia. Tres Ases, Paris, Zeppelin, Cesta, Goleta, Marte y Satelite pueden gestionarse como activos comerciales para mercado interno, exportacion e importaciones.", "img-productores-01.jpg", 31),
            ("en", "marcas", "Brands", "Brand architecture", "A portfolio prepared for different markets", "Tres Ases works alongside commercial brands that help organize programs, destinations and presentations for each customer.", "The brand system communicates origin, quality and consistency. Tres Ases, Paris, Zeppelin, Cesta, Goleta, Marte and Satelite can be managed as commercial assets for domestic market, exports and imports.", "img-productores-01.jpg", 31),
            ("es", "calendario-fruticola", "Calendario", "Calendario frutícola", "Temporada, cosecha y disponibilidad", "Una lectura simple para entender ventanas comerciales y momentos clave de peras, manzanas y frutas complementarias.", "El calendario ordena cosecha, acondicionamiento, frio, poda y disponibilidad comercial para que los equipos puedan comunicar temporada con precision.", "img-estadisticas-01.svg", 33),
            ("en", "calendario-fruticola", "Calendar", "Fruit calendar", "Season, harvest and availability", "A simple view to understand commercial windows and key moments for pears, apples and complementary fruit.", "The calendar organizes harvest, conditioning, cold storage, pruning and commercial availability so teams can communicate seasonality with precision.", "img-estadisticas-01.svg", 33),
            ("es", "catalogo", "Catálogo", "Catálogo comercial", "Productos, variedades y presentaciones", "Una guia comercial para compradores profesionales: peras, manzanas, frutas de carozo y productos complementarios.", "Cada ficha puede administrarse desde Django para actualizar variedades, origenes, packaging, disponibilidad y mensajes comerciales por temporada.", "img-productos-01.jpg", 32),
            ("en", "catalogo", "Catalog", "Commercial catalog", "Products, varieties and presentations", "A commercial guide for professional buyers: pears, apples, stone fruit and complementary products.", "Each profile can be managed from Django to update varieties, origins, packaging, availability and seasonal commercial messages.", "img-productos-01.jpg", 32),
        ]
        for lang, slug, menu_label, title, eyebrow, lead, body, image, order in extra_pages:
            page = SitePage.objects.create(
                idioma=lang,
                slug=slug,
                menu_label=menu_label,
                ceja=eyebrow,
                titulo=title,
                bajada=lead,
                cuerpo=body,
                imagen_estatica=IMG.format(image),
                orden=order,
            )
            created_pages[(lang, slug)] = page

        page_items = [
            ("es", "nuestra-cosecha", "1.100 has.", "Superficie productiva", "Campos propios y asociados monitoreados por equipos tecnicos.", "Escala", "img-productores-00.jpg", 1, True),
            ("es", "nuestra-cosecha", "3 empaques", "Infraestructura", "Plantas ubicadas en zonas productivas estrategicas.", "Operacion", "img-empacadores-00.jpg", 2, False),
            ("es", "nuestra-cosecha", "1.100.000 cajas", "Capacidad de frio", "Frio y acondicionamiento para sostener calidad comercial.", "Frio", "img-estadisticas-02.png", 3, False),
            ("en", "nuestra-cosecha", "1,100 ha", "Productive area", "Owned and associated orchards monitored by technical teams.", "Scale", "img-productores-00.jpg", 1, True),
            ("en", "nuestra-cosecha", "3 packing houses", "Infrastructure", "Facilities located in strategic production areas.", "Operation", "img-empacadores-00.jpg", 2, False),
            ("en", "nuestra-cosecha", "1,100,000 boxes", "Cold capacity", "Cold storage and conditioning to preserve commercial quality.", "Cold", "img-estadisticas-02.png", 3, False),
            ("es", "otras-frutas", "Palta", "Hass", "Origen Chile / Peru. Presentacion tipo Bliss 11,2 kg.", "Enero a diciembre", "img-productos-palta.jpg", 1, True),
            ("es", "otras-frutas", "Kiwi", "Hayward", "Origen Italia / Chile. Presentacion tipo Bliss 10 kg.", "Enero a diciembre", "img-productos-kiwi.jpg", 2, False),
            ("es", "otras-frutas", "Naranjas", "Valencia / Salustiana / Navel", "Origen España. Producto de contraestacion para completar programas.", "Diciembre a abril", "img-productos-naranjas.jpg", 3, False),
            ("es", "otras-frutas", "Pomelo", "Star Ruby", "Origen Chile. Presentacion en plateau 14 kg.", "Octubre a marzo", "img-productos-pomelo.jpg", 4, False),
            ("es", "otras-frutas", "Uva", "Red Globe", "Origen Chile / Brasil. Presentacion en plateau 8 kg.", "Mayo a diciembre", "img-productos-uva.jpg", 5, False),
            ("es", "otras-frutas", "Nueces", "Chandler", "Origen Argentina. Presentacion en bolsa o caja de 10 kg.", "Todo el año", "img-productos-nueces.jpg", 6, False),
            ("en", "otras-frutas", "Avocado", "Hass", "Origin Chile / Peru. Bliss 11.2 kg pack.", "January to December", "img-productos-palta.jpg", 1, True),
            ("en", "otras-frutas", "Kiwi", "Hayward", "Origin Italy / Chile. Bliss 10 kg pack.", "January to December", "img-productos-kiwi.jpg", 2, False),
            ("en", "otras-frutas", "Oranges", "Valencia / Salustiana / Navel", "Origin Spain. Counter-season product to complete programs.", "December to April", "img-productos-naranjas.jpg", 3, False),
            ("en", "otras-frutas", "Grapefruit", "Star Ruby", "Origin Chile. Plateau 14 kg pack.", "October to March", "img-productos-pomelo.jpg", 4, False),
            ("en", "otras-frutas", "Grape", "Red Globe", "Origin Chile / Brazil. Plateau 8 kg pack.", "May to December", "img-productos-uva.jpg", 5, False),
            ("en", "otras-frutas", "Walnuts", "Chandler", "Origin Argentina. 10 kg bag or box.", "Year round", "img-productos-nueces.jpg", 6, False),
            ("es", "exportacion", "Union Europea", "Destinos", "Programas comerciales para compradores de distintos mercados.", "Destino", "img-mapa-01.png", 1, True),
            ("es", "exportacion", "Rusia y Europa del Este", "Destinos", "Tradicion exportadora con marcas reconocidas.", "Destino", "img-exportadores-00.jpg", 2, False),
            ("es", "exportacion", "Medio Oriente y Asia", "Destinos", "Soluciones ajustadas a requisitos comerciales y logisticos.", "Destino", "img-logistica-00.jpg", 3, False),
            ("en", "exportacion", "European Union", "Destinations", "Commercial programs for buyers across different markets.", "Destination", "img-mapa-01.png", 1, True),
            ("en", "exportacion", "Russia and Eastern Europe", "Destinations", "Export tradition with recognized brands.", "Destination", "img-exportadores-00.jpg", 2, False),
            ("en", "exportacion", "Middle East and Asia", "Destinations", "Solutions adjusted to commercial and logistics requirements.", "Destination", "img-logistica-00.jpg", 3, False),
            ("es", "mercado-argentino", "Ventas", "ventas@tresases.com.ar", "Canal comercial para mercado argentino y programas de abastecimiento.", "Contacto", "img-logos.jpg", 1, True),
            ("es", "mercado-argentino", "Importaciones", "importacion@tresases.com.ar", "Desarrollo de proveedores y productos importados de alta demanda.", "Contacto", "img-importadores-00.jpg", 2, False),
            ("en", "mercado-argentino", "Sales", "ventas@tresases.com.ar", "Commercial channel for the Argentine market and supply programs.", "Contact", "img-logos.jpg", 1, True),
            ("en", "mercado-argentino", "Imports", "importacion@tresases.com.ar", "Supplier development and high-demand imported products.", "Contact", "img-importadores-00.jpg", 2, False),
            ("es", "recetas", "Manzanas asadas", "Postre rapido", "Una preparacion simple para aprovechar el sabor natural de la manzana.", "Receta", "img-recetas-recetas-01.jpg", 1, True),
            ("es", "recetas", "Tarta de manzana", "Clasico de fruta", "Masa, manzana y una presentacion ideal para compartir.", "Receta", "img-productos-01.jpg", 2, False),
            ("es", "recetas", "Peras al vino", "Postre tradicional", "Peras cocidas con notas especiadas y color intenso.", "Receta", "img-productos-otras-frutas.jpg", 3, False),
            ("en", "recetas", "Baked apples", "Quick dessert", "A simple preparation to enjoy the natural flavor of apples.", "Recipe", "img-recetas-recetas-01.jpg", 1, True),
            ("en", "recetas", "Apple tart", "Fruit classic", "Pastry, apple and a presentation made for sharing.", "Recipe", "img-productos-01.jpg", 2, False),
            ("en", "recetas", "Pears in wine", "Traditional dessert", "Pears cooked with spiced notes and intense color.", "Recipe", "img-productos-otras-frutas.jpg", 3, False),
            ("es", "vida-saludable", "Propiedades de la manzana", "Bienestar", "Fruta practica para una alimentacion cotidiana, fresca y natural.", "Nota", "img-vida-saludable-vida-saludable-01.jpg", 1, True),
            ("es", "vida-saludable", "Propiedades de la pera", "Nutricion", "Una fruta versatil, sabrosa y disponible para multiples momentos de consumo.", "Nota", "img-frutas-a-tu-salud.svg", 2, False),
            ("en", "vida-saludable", "Apple properties", "Wellness", "A practical fruit for everyday, fresh and natural nutrition.", "Article", "img-vida-saludable-vida-saludable-01.jpg", 1, True),
            ("en", "vida-saludable", "Pear properties", "Nutrition", "A versatile and flavorful fruit for multiple consumption moments.", "Article", "img-frutas-a-tu-salud.svg", 2, False),
            ("es", "contacto", "Oficina central", "Lisandro de la Torre 100, Cipolletti, Rio Negro", "tresases@tresases.com.ar / +54 299 477-2183", "Head office", "img-contacto-01.jpg", 1, True),
            ("es", "contacto", "Ventas", "ventas@tresases.com.ar", "Consultas comerciales, disponibilidad y programas.", "Area", "img-exportadores-01.jpg", 2, False),
            ("es", "contacto", "Administracion y RRHH", "administracion@tresases.com.ar / rrhh@tresases.com.ar", "Consultas institucionales y postulaciones.", "Area", "img-productores-00.jpg", 3, False),
            ("en", "contacto", "Head office", "Lisandro de la Torre 100, Cipolletti, Rio Negro", "tresases@tresases.com.ar / +54 299 477-2183", "Head office", "img-contacto-01.jpg", 1, True),
            ("en", "contacto", "Sales", "ventas@tresases.com.ar", "Commercial inquiries, availability and programs.", "Area", "img-exportadores-01.jpg", 2, False),
            ("en", "contacto", "Administration and HR", "administracion@tresases.com.ar / rrhh@tresases.com.ar", "Institutional inquiries and applications.", "Area", "img-productores-00.jpg", 3, False),
        ]
        for lang, slug, title, subtitle, detail, data, image, order, featured in page_items:
            PageItem.objects.create(
                page=created_pages[(lang, slug)],
                titulo=title,
                subtitulo=subtitle,
                detalle=detail,
                dato=data,
                imagen_estatica=IMG.format(image),
                orden=order,
                destacado=featured,
            )

        extra_page_items = [
            ("es", "marcas", "Tres Ases", "Marca insignia", "Origen argentino, trayectoria productiva y presencia comercial internacional.", "Core brand", "img-logo-tres-ases.svg", 1, True),
            ("es", "marcas", "Paris", "Marca comercial", "Una marca para ordenar programas y presentaciones en canales especificos.", "Brand", "img-logo-paris.svg", 2, False),
            ("es", "marcas", "Zeppelin", "Marca comercial", "Identidad complementaria para mercados y programas de fruta fresca.", "Brand", "img-logo-zeppelin.svg", 3, False),
            ("es", "marcas", "Cesta", "Marca comercial", "Portfolio visual para fortalecer reconocimiento en destino.", "Brand", "img-logo-cesta.svg", 4, False),
            ("es", "marcas", "Goleta / Marte / Satelite", "Marcas de apoyo", "Arquitectura comercial flexible para distintas necesidades de abastecimiento.", "Portfolio", "img-logo-goleta.svg", 5, False),
            ("en", "marcas", "Tres Ases", "Signature brand", "Argentine origin, productive track record and international commercial presence.", "Core brand", "img-logo-tres-ases.svg", 1, True),
            ("en", "marcas", "Paris", "Commercial brand", "A brand to organize programs and presentations in specific channels.", "Brand", "img-logo-paris.svg", 2, False),
            ("en", "marcas", "Zeppelin", "Commercial brand", "Complementary identity for fresh-fruit markets and programs.", "Brand", "img-logo-zeppelin.svg", 3, False),
            ("en", "marcas", "Cesta", "Commercial brand", "Visual portfolio to strengthen recognition at destination.", "Brand", "img-logo-cesta.svg", 4, False),
            ("en", "marcas", "Goleta / Marte / Satelite", "Support brands", "Flexible commercial architecture for different supply needs.", "Portfolio", "img-logo-goleta.svg", 5, False),
            ("es", "calendario-fruticola", "Peras", "Cosecha: enero a marzo", "Poda y manejo de invierno, cosecha de verano y disponibilidad comercial extendida segun conservacion.", "Ene-Mar", "img-productos-01.jpg", 1, True),
            ("es", "calendario-fruticola", "Manzanas", "Cosecha: enero a abril", "Variedades tradicionales con programas comerciales de temporada y abastecimiento posterior.", "Ene-Abr", "img-home-01.jpg", 2, False),
            ("es", "calendario-fruticola", "Frutas de carozo", "Ventana: diciembre a marzo", "Ciruelas y duraznos para completar campanas de verano y mercado interno.", "Dic-Mar", "img-productos-otras-frutas.jpg", 3, False),
            ("es", "calendario-fruticola", "Importados", "Disponibilidad segun origen", "Palta, kiwi, citricos, uva y nueces para complementar la canasta durante el año.", "Variable", "img-importadores-00.jpg", 4, False),
            ("en", "calendario-fruticola", "Pears", "Harvest: January to March", "Winter pruning and management, summer harvest and extended commercial availability depending on storage.", "Jan-Mar", "img-productos-01.jpg", 1, True),
            ("en", "calendario-fruticola", "Apples", "Harvest: January to April", "Traditional varieties with seasonal commercial programs and later supply.", "Jan-Apr", "img-home-01.jpg", 2, False),
            ("en", "calendario-fruticola", "Stone fruit", "Window: December to March", "Plums and peaches to complete summer campaigns and domestic market needs.", "Dec-Mar", "img-productos-otras-frutas.jpg", 3, False),
            ("en", "calendario-fruticola", "Imports", "Availability by origin", "Avocado, kiwi, citrus, grapes and walnuts to complement the basket throughout the year.", "Variable", "img-importadores-00.jpg", 4, False),
            ("es", "catalogo", "Peras", "Williams/Bartlett, Red Bartlett, Packham's Triumph, Beurre D'Anjou, Abate Fetel, Bosc", "Producto central para programas de exportacion y abastecimiento local.", "Pepita", "img-productos-01.jpg", 1, True),
            ("es", "catalogo", "Manzanas", "Red Delicious, Granny Smith, Royal Gala, Pink Lady", "Variedades tradicionales para consumo fresco, programas comerciales y marca.", "Pepita", "img-home-01.jpg", 2, False),
            ("es", "catalogo", "Ciruelas y duraznos", "Frutas de carozo de temporada", "Complemento comercial para ventanas de verano y mercado argentino.", "Carozo", "img-productos-otras-frutas.jpg", 3, False),
            ("es", "catalogo", "Complementarios", "Palta, kiwi, citricos, uva y nueces", "Productos importados o complementarios para ampliar la canasta del cliente.", "Imports", "img-importadores-00.jpg", 4, False),
            ("en", "catalogo", "Pears", "Williams/Bartlett, Red Bartlett, Packham's Triumph, Beurre D'Anjou, Abate Fetel, Bosc", "Core product for export programs and local supply.", "Pome fruit", "img-productos-01.jpg", 1, True),
            ("en", "catalogo", "Apples", "Red Delicious, Granny Smith, Royal Gala, Pink Lady", "Traditional varieties for fresh consumption, commercial programs and brand presence.", "Pome fruit", "img-home-01.jpg", 2, False),
            ("en", "catalogo", "Plums and peaches", "Seasonal stone fruit", "Commercial complement for summer windows and the Argentine market.", "Stone fruit", "img-productos-otras-frutas.jpg", 3, False),
            ("en", "catalogo", "Complementary products", "Avocado, kiwi, citrus, grapes and walnuts", "Imported or complementary products to expand the customer basket.", "Imports", "img-importadores-00.jpg", 4, False),
        ]
        for lang, slug, title, subtitle, detail, data, image, order, featured in extra_page_items:
            PageItem.objects.create(
                page=created_pages[(lang, slug)],
                titulo=title,
                subtitulo=subtitle,
                detalle=detail,
                dato=data,
                imagen_estatica=IMG.format(image),
                orden=order,
                destacado=featured,
            )

        User = get_user_model()
        if not User.objects.filter(username="admin").exists():
            User.objects.create_superuser("admin", "admin@tresases.com.ar", "admin123")

        self.stdout.write(self.style.SUCCESS("Contenido inicial cargado. Admin: admin / admin123"))
