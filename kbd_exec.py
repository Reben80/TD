def onValueChange(channel, sampleIndex, val, prev):
    if val == 0:
        return

    key = channel.name  # e.g. 'k1', 'k2', 'kq'
    debug("pressed:", key)

    # strip leading 'k' if present
    if key.startswith('k'):
        key = key[1:]

    # number keys 1..9
    if key.isdigit():
        n = int(key)
        if 1 <= n <= 9:
            op('idx_const').par.value0 = n
            op('pattern_photo').par.reload.pulse()
            op('city_photo').par.reload.pulse()
        return

    # letters for 10..17
    keymap = {'q':10,'w':11,'e':12,'r':13,'t':14,'y':15,'u':16,'i':17}
    if key in keymap:
        op('idx_const').par.value0 = keymap[key]
        op('pattern_photo').par.reload.pulse()
        op('city_photo').par.reload.pulse()
    return
