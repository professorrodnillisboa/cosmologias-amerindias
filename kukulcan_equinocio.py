# Verificando o alinhamento solar em Chichén Itzá
# Equinócio de primavera — pirâmide de Kukulcán (Maia)

from astropy.coordinates import EarthLocation, AltAz, get_sun
from astropy.time import Time
import astropy.units as u

# Coordenadas de Chichén Itzá
chichen_itza = EarthLocation(
    lat=20.6843*u.deg,
    lon=-88.5678*u.deg
)

# Equinócio de março de 2024
equinox = Time("2024-03-20 18:00")
frame = AltAz(obstime=equinox, location=chichen_itza)
sun = get_sun(equinox).transform_to(frame)

print(f"Azimute do Sol: {sun.az:.2f}")
print(f"Altitude do Sol: {sun.alt:.2f}")
