def ba_format_ido(masodperc):
    perc = masodperc // 60
    maradek = masodperc % 60
    if perc > 0:
        return f"{perc} perc {maradek} mp"
    else:
        return f"{maradek} mp"
