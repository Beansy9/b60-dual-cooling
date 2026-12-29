"""Offline structural and inventory check. No CAD packages required."""
from pathlib import Path
import struct
import xml.etree.ElementTree as ET
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]
folder = root / 'print'
stls = list((folder / 'STL').glob('*.stl'))
assert len(stls) == 20
for path in stls:
    data = path.read_bytes()
    count = struct.unpack_from('<I', data, 80)[0]
    assert count > 0 and len(data) == 84 + 50 * count, path
for key, plates, objects in [('ASA', 12, 15), ('TPU', 2, 6)]:
    with ZipFile(folder / f'B60_R7_{key}.3mf') as z:
        assert z.testzip() is None
        config = ET.fromstring(z.read('Metadata/model_settings.config'))
        model = ET.fromstring(z.read('3D/3dmodel.model'))
        assert model.get('unit') == 'millimeter'
        assert len(config.findall('plate')) == plates
        built = [e.get('objectid') for e in model.findall('.//{*}build/{*}item')]
        ids = []
        for num, plate in enumerate(config.findall('plate'), 1):
            name = plate.find("metadata[@key='plater_name']").get('value')
            assert name.startswith(f'{key} {num:02}_')
            assert (folder/'STL'/(name.replace(' ', '_')+'.stl')).exists()
            ids += [e.get('value') for e in plate.findall("model_instance/metadata[@key='object_id']")]
        assert sorted(built) == sorted(ids) and len(set(ids)) == objects
        print(key, plates, 'plates,', objects, 'meshes')
assert (root/'docs'/'CaseFit_R7.pdf').read_bytes().startswith(b'%PDF')
print('20 STL files and the release inventory passed')
