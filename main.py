import shutil
import os
from pathlib import Path
import sys
import pretty_midi
from litemapy import Region, BlockState

input_folder = sys.argv[1]
output_filename = Path(input_folder).name

destination_folder = "C:\\Users\\gulim\\AppData\\Roaming\\ModrinthApp\\profiles\\Fabric 26.3\\schematics"

base_bpm = 150
sec_per_beat = 60/base_bpm
repeater_delay = 2

def load_midi_file(midi_filename):
    midi_data = pretty_midi.PrettyMIDI(os.path.join(input_folder, midi_filename))
    notes = {}
    length = 0
    for instrument in midi_data.instruments:
        for note in instrument.notes:
            length = max(length, note.end/repeater_delay)
            pitch = min(max(note.pitch-54, 0), 24)
            notes[round(note.start/sec_per_beat*4/repeater_delay)] = str(pitch)
    return notes, length

def get_block_count(midi_filename):
    _, length = load_midi_file(midi_filename)
    block_count = int(length/sec_per_beat*4)
    return block_count

def convert(midi_filename, block_count, reg, row):
    notes, _ = load_midi_file(midi_filename)
    for i in range(block_count):
        if i in notes:
            reg[i*2+1, 0, row*2] = BlockState("minecraft:note_block", note=notes[i])
        else:
            reg[i*2+1, 0, row*2] = BlockState("minecraft:grass_block")
        reg[i*2, 0, row*2] = BlockState("minecraft:repeater", facing="west", delay=str(repeater_delay))


if __name__ == "__main__":
    max_block_count = 0
    for filename in os.listdir(input_folder):
        max_block_count = max(max_block_count, get_block_count(filename))

    rows = len(os.listdir(input_folder))
    reg = Region(0, 0, 0, max_block_count*2, 1, rows*2)

    for i, filename in enumerate(os.listdir(input_folder)):
        convert(filename, max_block_count, reg, i)

    litematic_filename = output_filename+".litematic"
    schem = reg.as_schematic(name=output_filename)
    schem.save(litematic_filename)

    print(f"saved to {litematic_filename}")

    shutil.move(litematic_filename, os.path.join(destination_folder, litematic_filename))
