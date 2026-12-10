import shutil
import os
import pretty_midi
from litemapy import Region, BlockState

base_folder = "midis"

def convert(midi_filename):
    midi_data = pretty_midi.PrettyMIDI(os.path.join(base_folder, midi_filename))
    destination_folder = "C:\\Users\\gulim\\AppData\\Roaming\\ModrinthApp\\profiles\\Fabric 26.3\\schematics"
    output_filename = midi_filename[:-4]

    base_bpm = 150
    sec_per_beat = 60/base_bpm
    length = 0
    notes = {}
    for instrument in midi_data.instruments:
        for note in instrument.notes:
            length = max(length, note.end)
            pitch = min(max(note.pitch-54, 0), 24)
            notes[round(note.start/sec_per_beat*4)] = str(pitch)

    block_count = int(length/sec_per_beat*4)

    print(f"read {midi_filename}")

    reg = Region(0, 0, 0, block_count*2, 1, 1)

    for i in range(block_count):
        if i in notes:
            reg[i*2+1, 0, 0] = BlockState("minecraft:note_block", note=notes[i])
        else:
            reg[i*2+1, 0, 0] = BlockState("minecraft:grass_block")
        reg[i*2, 0, 0] = BlockState("minecraft:repeater", facing="west")

    litematic_filename = output_filename+".litematic"
    schem = reg.as_schematic(name="test")
    schem.save(litematic_filename)

    print(f"saved to {litematic_filename}")

    shutil.move(litematic_filename, os.path.join(destination_folder, litematic_filename))

if __name__ == "__main__":
    for filename in os.listdir(base_folder):
        convert(filename)
