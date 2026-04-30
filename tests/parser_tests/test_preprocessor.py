import importlib
from enum import Enum
from typing import Annotated, Optional

from mappingservice_plugincore.Preprocessor import Preprocessor
from pydantic import BaseModel, Field

class Entry(BaseModel):
    startTime: Annotated[
        Optional[str],
        Field(
            description='(Optional)- Start time of the measurement in the format YYYY-MM-DDTHH:mm:ss.sssZ',
            pattern='^(\\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}(\\.\\d+)?Z?)$',
        ),
    ] = None
    
class MockUnits(Enum):
    Pa = 'Pa'
    hPa = 'hPa'
    kPa = 'kPa'
    MPa = 'MPa'
    GPa = 'GPa'
    mbar = 'mbar'
    bar = 'bar'
    psi = 'psi'
    µV = 'µV'
    mV = 'mV'
    V = 'V'
    kV = 'kV'
    MV = 'MV'
    pA = 'pA'
    nA = 'nA'
    µA = 'µA'
    mA = 'mA'
    A = 'A'
    degree = 'degree'
    radian = 'radian'
    ps = 'ps'
    ns = 'ns'
    µs = 'µs'
    ms = 'ms'
    s = 's'
    min = 'min'
    hr = 'hr'
    meV = 'meV'
    eV = 'eV'
    keV = 'keV'
    MeV = 'MeV'
    nJ = 'nJ'
    mJ = 'mJ'
    µJ = 'µJ'
    J = 'J'
    kJ = 'kJ'
    MJ = 'MJ'
    fm = 'fm'
    pm = 'pm'
    nm = 'nm'
    µm = 'µm'
    mm = 'mm'
    cm = 'cm'
    m = 'm'

class TestPreprocessor:

    def test_unit_replacement(self):
        input_dict = {
            "some": {
                "nested": {
                    "units": [
                        {"unit": "degr"},
                        {"unit": "°"},
                        {"unit": "kV"},
                        {"unit": "um"}
                    ]
                }
            }
        }

        # Collect all unit values that are allowed
        all_units = set([x.value for x in MockUnits])

        Preprocessor.normalize_all_units(input_dict)
        normalized_units = [x["unit"] for x in input_dict['some']['nested']['units']]
        assert not [x for x in normalized_units if x not in all_units]

    def test_date_preprocessing(self):
        input_date = {"Date": "12 Apr 2015", "Time": "14:15:00"}
        normalized = Preprocessor.normalize_datetime(input_date)

        semEntry = Entry(startTime=normalized)
        assert semEntry.startTime == "2015-04-12T14:15:00Z"

        input_date = {"Date": "2015/04/12", "Time": "14:15:00"}
        normalized = Preprocessor.normalize_datetime(input_date)

        semEntry = Entry(startTime=normalized)
        assert semEntry.startTime == "2015-04-12T14:15:00Z"

        input_date = {"Date": "2015/04/12", "Time": "14:15:00+03:00"}
        normalized = Preprocessor.normalize_datetime(input_date)

        semEntry = Entry(startTime=normalized)
        assert semEntry.startTime == "2015-04-12T11:15:00Z"

        input_date = {"Date": "2015/04/12", "Time": "14:15:00Z"}
        normalized = Preprocessor.normalize_datetime(input_date)

        semEntry = Entry(startTime=normalized)
        assert semEntry.startTime == "2015-04-12T14:15:00Z"

        input_date = {"Date": "12 Apr 2015"}
        normalized = Preprocessor.normalize_datetime(input_date)

        semEntry = Entry(startTime=normalized)
        assert semEntry.startTime == "2015-04-12T00:00:00Z"
