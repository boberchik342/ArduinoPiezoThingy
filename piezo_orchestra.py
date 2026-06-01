from buzzer import Buzzer


class PiezoOrchestra:
    def __init__(self, buzzers: list[Buzzer]):
        self.buzzers: list[Buzzer] = buzzers
        self.notes: dict[int, Buzzer] = {}
        self.ignored_notes: dict[int, float] = {}
        self.important_notes_on = 0

    def play_note(self, note, priority, time):
        target_buzzer = self.notes.get(note)
        if target_buzzer is not None:
            target_buzzer.set_priority(max(target_buzzer.priority, priority))
            return
        min_priority = priority
        for buzzer in self.buzzers:
            if not buzzer.is_playing:
                target_buzzer = buzzer
                break
            if buzzer.priority < min_priority:
                min_priority = buzzer.priority
                target_buzzer = buzzer

        if target_buzzer is not None:
            if target_buzzer.is_playing:
                self.ignored_notes[target_buzzer.note] = target_buzzer.priority
                self.notes.pop(target_buzzer.note, None)

            target_buzzer.play_note(note, priority, time)
            self.ignored_notes.pop(note, None)
            self.notes[note] = target_buzzer
        else:
            self.ignored_notes[note] = max(priority, self.ignored_notes.get(note, priority))

    def stop_note(self, note, time):
        buzzer = self.notes.pop(note, None)
        if buzzer is None:
            self.ignored_notes.pop(note, None)
            return

        best_note = None
        max_priority = None
        for note, priority in self.ignored_notes.items():
            if max_priority is None or priority > max_priority:
                max_priority = priority
                best_note = note

        if best_note is not None:
            self.ignored_notes.pop(best_note)
            buzzer.play_note(best_note, max_priority, time)
            self.notes[best_note] = buzzer
        else:
            buzzer.stop_playing(time)
