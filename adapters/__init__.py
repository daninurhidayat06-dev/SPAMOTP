from adapters.danacita import DanacitaAdapter
from adapters.kredito import KreditoAdapter
from adapters.maucash import MaucashAdapter
from adapters.gojek import GojekAdapter
from adapters.harvestcake import HarvestcakeAdapter
from adapters.oyo import OyoAdapter

ADAPTERS = [
    DanacitaAdapter(),
    KreditoAdapter(),
    MaucashAdapter(),
    GojekAdapter(),
    HarvestcakeAdapter(),
    OyoAdapter(),
]
