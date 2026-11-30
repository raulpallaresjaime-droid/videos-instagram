# Imágenes y clips del capítulo 12 (normas de Raúl: caras con rótulo, cambio cada 6-10 s, clips en al menos 1 de cada 2 escenas).
# Uso:  python3 build_spec.py && python3 imagenes.py
# Clips: «The Battle of Midway» (1942, John Ford, US Navy, en color: imágenes reales de la batalla).
import json, os
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, '..', '..'))
spec = json.load(open(os.path.join(here, 'spec.json')))
S = spec['scenes']

def ok(p): return os.path.exists(os.path.join(here, p)) or os.path.exists(os.path.join(root, p))
def L(src, cue=None, **kw):
    d = {('clip' if src.endswith('.mp4') else 'img'): src, **kw}
    if cue: d['cue'] = cue
    return d
def who(name, role): return {'name': name, 'role': role}
C, I, P = 'clips/', 'img/', 'personas/'
F = ' · «The Battle of Midway» (John Ford, US Navy, 1942)'
YAMAMOTO = who('Isoroku Yamamoto', 'Jefe de la Flota Combinada japonesa')
NAGUMO = who('Chuichi Nagumo', 'Vicealmirante, jefe de los portaaviones')
NIMITZ = who('Chester W. Nimitz', 'Almirante, jefe de la Flota del Pacífico')
SPRUANCE = who('Raymond A. Spruance', 'Contraalmirante, Enterprise y Hornet')
FLETCHER = who('Frank Jack Fletcher', 'Contraalmirante, Yorktown')
ROCHEFORT = who('Joseph Rochefort', 'Jefe de los descifradores de Pearl Harbor')

M = {
 0: ([L(C+'f_cielo_batalla.mp4', t=0, cap='Combate aéreo sobre la flota, junio de 1942'+F), L(I+'sbd.jpg', 'caen en picado', cap='Un bombardero en picado Dauntless despega del Enterprise, mayo de 1942'),
      L(I+'hiryu.jpg', 'en cinco minutos', cap='Un portaaviones japonés en llamas, Midway')], {'shade': True}),
 1: ([L(C+'f_portaaviones.mp4', cap='Un portaaviones estadounidense en Midway'+F), L(I+'portaaviones.jpg', 'habian atacado pearl harbor', cap='Aviones en la cubierta del Akagi antes de Pearl Harbor, noviembre de 1941')], {'shade': True}),
 2: ([L(C+'f_mapa.mp4', cap='Midway en el mapa del Pacífico'+F), L(I+'mapa.jpg', 'su imperio', cap='El avance japonés en el Pacífico, 1942')], {'shade': True}),
 3: ([L(P+'yamamoto.jpg', 'isoroku yamamoto', fy=0.2, who=YAMAMOTO), L(C+'f_flota.mp4', 'los portaaviones', cap='Barcos de la flota estadounidense'+F)], {'side': 'right'}),
 4: ([L(I+'doolittle.jpg', cap='Un B-25 despega del Hornet hacia Tokio, 18 de abril de 1942'), L(I+'doolittle2.jpg', 'doolittle', cap='Los bombarderos de Doolittle en la cubierta del Hornet')], {'shade': True}),
 5: ([L(C+'f_atolon.mp4', cap='El atolón de Midway'+F), L(I+'atolon.jpg', '2.100 kilometros', cap='Midway: la isla de Arena y la isla Oriental')], {'shade': True}),
 6: ([L(I+'atolon.jpg', dark=True), L(P+'yamamoto.jpg', 'para destruirlos', fy=0.2, dark=True)], {}),
 7: ([L(I+'kaga.jpg', cap='El portaaviones Kaga, años treinta'), L(C+'f_lancha.mp4', 'aleutianas', dark=True)], {'shade': True}),
 8: ([L(I+'akagi.jpg', cap='El portaaviones Akagi'), L(P+'nagumo.jpg', 'chuichi nagumo', fy=0.2, who=NAGUMO)], {'side': 'right'}),
 9: ([L(I+'coral.jpg', cap='El Lexington en llamas, mar del Coral, 8 de mayo de 1942'), L(C+'f_cielo_batalla.mp4', 'todo lo hicieron los aviones', clipStart=6, dark=True)], {'shade': True}),
 10: ([L(I+'lexington.jpg', cap='La tripulación abandona el Lexington, 8 de mayo de 1942'), L(C+'f_cielo_batalla.mp4', 'ninguno de los dos', clipStart=10, dark=True)], {'shade': True}),
 11: ([L(C+'f_hidroavion.mp4', clipStart=4, cap='Patrulla sobre Midway'+F), L(C+'f_tripulacion.mp4', 'llevaba meses', clipStart=6, cap='Marinos en Midway'+F), L(P+'rochefort.jpg', 'joseph rochefort', fy=0.2, who=ROCHEFORT)], {'shade': True}),
 12: ([L(P+'rochefort.jpg', fy=0.2, dark=True), L(I+'atolon.jpg', 'que era af', cap='Midway desde el aire, noviembre de 1941')], {}),
 13: ([L(P+'rochefort.jpg', fy=0.2, who=ROCHEFORT), L(C+'f_atolon.mp4', 'era midway', clipStart=3, cap='Midway'+F)], {'shade': True}),
 14: ([L(C+'f_tripulacion.mp4', cap='La guarnición de Midway'+F), L(C+'f_hidroavion.mp4', 'af tiene poca agua', cap='Un hidroavión patrulla sobre Midway'+F)], {}),
 15: ([L(C+'f_piloto_hidro.mp4', cap='Un piloto de patrulla'+F), L(C+'f_vigias.mp4', 'conocia buena parte', clipStart=5, dark=True)], {'shade': True}),
 16: ([L(P+'nimitz.jpg', 'chester nimitz', fy=0.2, who=NIMITZ), L(C+'f_vigias.mp4', 'atacar primero', cap='Vigías en Midway'+F)], {'side': 'right'}),
 17: ([L(C+'f_portaaviones.mp4', clipStart=4, cap='Portaaviones de la Flota del Pacífico'+F), L(I+'yorktown_dique.jpg', 'el yorktown', cap='El Yorktown en el dique seco de Pearl Harbor, mayo de 1942')], {'shade': True}),
 18: ([L(I+'yorktown_dique.jpg', dark=True), L(C+'f_despegue.mp4', 'el 30 de mayo', cap='Aviones despegan de un portaaviones'+F)], {}),
 19: ([L(P+'fletcher.jpg', 'frank jack fletcher', fy=0.2, who=FLETCHER), L(P+'spruance.jpg', 'raymond spruance', fy=0.2, who=SPRUANCE)], {'side': 'right'}),
 20: ([L(C+'f_amanecer.mp4', cap='Amanecer en Midway'+F), L(C+'f_antiaereo_cielo.mp4', 'los vieron llegar', cap='Fuego antiaéreo sobre Midway'+F), L(C+'f_explosiones.mp4', 'derribados en minutos', dark=True)], {'shade': True}),
 21: ([L(C+'f_bombas_isla.mp4', cap='Bombas sobre Midway, 4 de junio de 1942'+F), L(C+'f_depositos.mp4', 'depositos de combustible', cap='Arden los depósitos de combustible'+F),
       L(P+'ford.jpg', 'john ford', fy=0.2, who=who('John Ford', 'Director de cine, comandante de la Marina'))], {'shade': True}),
 22: ([L(C+'f_b17.mp4', cap='Bombarderos B-17 en Midway'+F), L(I+'akagi_b17.jpg', 'bombarderos pesados', cap='El Akagi esquiva las bombas de los B-17, 4 de junio de 1942 (foto tomada desde un B-17)'), L(C+'f_sbd_aterriza.mp4', 'fue un desastre', cap='Un bombardero regresa a Midway'+F)], {}),
 23: ([L(P+'nagumo.jpg', 'nagumo tenia un problema', fy=0.2, who=NAGUMO), L(I+'akagi.jpg', 'en reserva', dark=True)], {'side': 'right'}),
 24: ([L(I+'portaaviones.jpg', cap='Aviones en la cubierta del Akagi, noviembre de 1941'), L(C+'f_aviones.mp4', 'llego un mensaje', dark=True)], {'shade': True}),
 25: ([L(I+'tone.jpg', cap='El crucero Tone, fotografiado en agosto de 1942'), L(C+'f_flota.mp4', 'un portaaviones', clipStart=5, dark=True)], {}),
 26: ([L(P+'nagumo.jpg', fy=0.2, dark=True), L(I+'akagi.jpg', 'eligio esperar', cap='El Akagi')], {'side': 'right'}),
 27: ([L(C+'f_depositos.mp4', clipStart=6, dark=True), L(C+'f_incendio.mp4', 'autenticos polvorines', dark=True)], {}),
 28: ([L(P+'spruance.jpg', 'spruance', fy=0.2, who=SPRUANCE), L(C+'f_despegue.mp4', 'lanzo todo lo que tenia', clipStart=5, cap='Despegue desde un portaaviones'+F)], {'side': 'right'}),
 29: ([L(I+'torpederos.jpg', cap='Un torpedero Devastator en el Enterprise, mayo de 1942'), L(C+'f_formacion.mp4', 'sin cazas', cap='Aviones estadounidenses sobre el mar'+F)], {'shade': True}),
 30: ([L(I+'torpedo8.jpg', cap='El escuadrón Torpedo 8 antes de Midway'), L(P+'gay.jpg', 'george gay', fx=0.68, fy=0.2, who=who('George H. Gay', 'Alférez, único superviviente de su escuadrón'))], {'side': 'right'}),
 31: ([L(C+'f_cielo_batalla.mp4', clipStart=3, cap='El cielo sobre la flota'+F), L(C+'f_restos.mp4', 'ni uno solo', cap='Restos de un avión'+F)], {'shade': True}),
 32: ([L(C+'f_antiaereos.mp4', cap='Artilleros antiaéreos'+F), L(C+'f_amanecer.mp4', 'de repente, vacio', clipStart=5, dark=True)], {}),
 33: ([L(P+'mcclusky.jpg', 'wade mcclusky', fy=0.2, who=who('C. Wade McClusky', 'Jefe de los bombarderos del Enterprise')), L(C+'f_sbd_vuelo.mp4', 'una estela blanca', cap='Un Dauntless en vuelo'+F)], {'side': 'right'}),
 34: ([L(C+'f_formacion.mp4', clipStart=4, cap='Aviones sobre el Pacífico'+F), L(I+'portaaviones.jpg', 'llenas de aviones', dark=True)], {'shade': True}),
 35: ([L(I+'sbd.jpg', dark=True), L(I+'kaga.jpg', 'el kaga', cap='El portaaviones Kaga, años treinta'), L(C+'f_incendio.mp4', 'el akagi', clipStart=4, dark=True)], {'shade': True}),
 36: ([L(C+'f_incendio.mp4', clipStart=6, cap='Fuego tras el ataque'+F), L(C+'f_ruinas.mp4', 'en unos cinco minutos', clipStart=4, dark=True)], {'shade': True}),
 37: ([L(C+'f_incendio.mp4', clipStart=2, dark=True), L(C+'f_ruinas.mp4', 'abandonar el akagi', dark=True)], {}),
 38: ([L(P+'yamaguchi.jpg', 'tamon yamaguchi', fy=0.2, who=who('Tamon Yamaguchi', 'Contraalmirante, a bordo del Hiryu')), L(C+'f_antiaereos.mp4', 'lanzo sus aviones', clipStart=4, dark=True)], {'side': 'right'}),
 39: ([L(I+'yorktown_hit.jpg', cap='El Yorktown alcanzado, 4 de junio de 1942'), L(C+'f_cielo_batalla.mp4', 'segunda oleada', clipStart=8, dark=True), L(I+'yorktown_escora.jpg', 'abandonarlo', cap='El Yorktown escorado')], {'shade': True}),
 40: ([L(P+'fletcher.jpg', fy=0.2, who=FLETCHER), L(C+'f_sbd_vuelo.mp4', 'encontraron al hiryu', clipStart=3, dark=True)], {'shade': True}),
 41: ([L(I+'hiryu.jpg', cap='El Hiryu ardiendo, fotografiado desde un avión japonés el 5 de junio de 1942')], {'shade': True}),
 42: ([L(P+'spruance.jpg', fy=0.2, who=SPRUANCE), L(C+'f_lancha.mp4', 'se retiro hacia el este', clipStart=3, dark=True)], {'side': 'right'}),
 43: ([L(I+'mikuma.jpg', cap='El crucero Mikuma, destrozado, 6 de junio de 1942'), L(C+'f_vigia_humo.mp4', 'suspendio la operacion', dark=True)], {'shade': True}),
 44: ([L(I+'yorktown_escora.jpg', cap='El Yorktown'), L(I+'yorktown_hunde.jpg', 'el yorktown aguanto', cap='El Yorktown se hunde, 7 de junio de 1942')], {'shade': True}),
 45: ([L(I+'mikuma.jpg', dark=True), L(C+'f_vigia_humo.mp4', 'cuatro portaaviones', clipStart=6, dark=True)], {}),
 46: ([L(C+'f_funeral.mp4', cap='Funeral en Midway'+F), L(C+'f_hombres.mp4', '307 hombres', cap='Supervivientes de Midway'+F)], {'shade': True}),
 47: ([L(C+'f_bandera.mp4', dark=True), L(C+'f_rescatado.mp4', 'los heridos', cap='Un herido evacuado en Midway'+F)], {'shade': True}),
 48: ([L(C+'f_portaaviones.mp4', clipStart=6, dark=True), L(C+'f_despegue.mp4', 'no podia reponerlos', clipStart=2, dark=True)], {}),
 49: ([L(I+'essex.jpg', cap='Portaaviones de la clase Essex, 1943-1945'), L(I+'guadalcanal.jpg', 'guadalcanal', cap='Desembarco en Guadalcanal, agosto de 1942')], {'shade': True}),
 50: ([L(C+'f_marines.mp4', cap='Marines en Midway'+F), L(C+'f_hombres.mp4', 'cuanto tardaria', clipStart=6, dark=True)], {}),
 51: ([L(I+'tone.jpg', 'un hidroavion', dark=True), L(C+'f_sbd_vuelo.mp4', 'un destructor', clipStart=4, dark=True)], {'shade': True}),
 52: ([L(C+'f_pilotos.mp4', cap='Pilotos de Midway'+F), L(C+'f_rescatados.mp4', 'los pilotos de los torpederos', cap='Pilotos rescatados en el mar'+F)], {'shade': True}),
 53: ([L(P+'rochefort.jpg', fy=0.2, who=ROCHEFORT), L(P+'gay.jpg', 'george gay vivio', fx=0.68, fy=0.2, who=who('George H. Gay', 'Superviviente del Torpedo 8'))], {'side': 'right'}),
 54: ([L(P+'ford.jpg', 'john ford', fy=0.2, who=who('John Ford', 'Director de «The Battle of Midway»')), L(C+'f_bandera_humo.mp4', 'gano el oscar', cap='La bandera sobre Midway en llamas'+F)], {'shade': True}),
 55: ([L(I+'midway_hoy.jpg', cap='Un albatros de Laysan en Midway, hoy'), L(I+'kaga.jpg', 'en 2019', dark=True), L(C+'f_albatros.mp4', 'siguen perdidos', dark=True)], {'shade': True}),
 56: ([L(C+'f_pilotos2.mp4', cap='Pilotos en Midway'+F), L(C+'f_soldado.mp4', 'el valor', dark=True)], {}),
 57: ([L(I+'hiryu.jpg', dark=True)], {}),
 58: ([L(C+'f_albatros.mp4', clipStart=6, dark=True), L(C+'f_amanecer.mp4', 'suscribete', clipStart=4, dark=True)], {}),
}

falta = set()
for i, (layers, opts) in M.items():
    sc = S[i]
    for x in layers:
        if not ok(x.get('img') or x.get('clip')): falta.add(x.get('img') or x.get('clip'))
    layers = [x for x in layers if ok(x.get('img') or x.get('clip'))]
    if not layers: continue
    side = opts.get('side', sc.get('side')); sc.pop('side', None)
    if side: sc['side'] = side
    if 'shade' in opts and not all(x.get('dark') for x in layers): sc['shade'] = opts['shade']
    if all(x.get('dark') for x in layers): sc.pop('shade', None)
    sc['imgs'] = layers
    if side == 'right' and 'html' in sc: sc['html'] = sc['html'].replace('class="ov center"', 'class="ov left"')

json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
n = sum(len(s.get('imgs', [])) or 1 for s in S)
nc = sum(1 for s in S if any('clip' in x for x in s.get('imgs', [])))
print(f'OK spec.json · {len(S)} escenas · {n} imágenes/clips · escenas con clip: {nc}/{len(S)}')
if falta: print('FALTAN:', sorted(falta))
