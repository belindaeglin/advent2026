def main():
    print("Hello from advent2026!")


directions = ["r", "o", "y", "g", "b", "v"]


def distance_travels(input: str) -> int:
    instructions = list(input)
    start_index = 0
    distance_traveled = 0

    for x in instructions:
        if x in directions[start_index + 1 :]:
            new_position = directions.index(x)
            distance_traveled += new_position - start_index
            start_index = new_position
        else: 
            new_position = directions.index(x)
            distance_traveled += 6 - start_index + new_position
            start_index = new_position

    return distance_traveled


if __name__ == "__main__":
    assert distance_travels("vbgyor") == 30
    assert distance_travels("roygbv") == 11
    assert distance_travels("vvvvvv") ==35
    print(distance_travels("oyoyryrrboorybovvyyrvvovryorvrbovoryovyvrryyyovrrovvryrorborobovoooyvybvrrbvvrrrobvvoooyorvbroyrryoboyvorvoyoyvrrvyroorvrrrovorvrrvrrrrrvbovbrvbyoryorrrorvbyoyvroororrroooobyrbrrobrvrrrrvooorobvrrovrovooryvyoobvvvrvvvyyroovrovrvbvrovbbyrrrorrbbvorbovyoovvbyoyyovrrrrbrvyrvyrvorrvryrorrrrvbrrvoryvrovyooyrvryrorbovrrvbryryoroboyooroooyyryorrvvryvooyovoboyovyryryyybyovrrvovooryyrryoboybvorrvrbbyvoyorovooyrobyrrryyooovvorvbobbryrrvvvorbrbvoorbrooroovboryvoryyyryobybbrrovoyvoryryrryrooooooyyrvvrvrrooovrvvryvyvrvoyorvyrbbbroyoyoooyroyyyoooryrryvryryvybrrrrbovvborvyyyvrvbvyyybyryryoyvvorvooooboorrooorrryvobbboyorrybrorvoyrrvryvoyrorboyryovoyoooorryrovrvvrrvrboobrvrvrvroobybyrryorvybvoyovrybyrroovrovrrovbyoroorvyvooooyrrooyovrrvborooroyyovbrroyvrbvyyvyoryyoovovoybrobryorovroyoorbvbyvyyrryorboyovoovybororrryvovvoryovoororvvryrrobrovyvovryvyovoryrryrvvvvybyrbyvvvybrrrrborororrrvvyvvorrybvvbyoyrrovrvvorvbrorrovrvrvoorovyvbyrbyboybbovorvborroovbryorvrrorrbvovororyrvyroovooyrbyvyrvvyrvryrvoyvoyyyrovvybyyrobrrrvrvyoorrbvrvyobbyvvyoyoyvryorrrororryvoryyoyvvvbvybrrybo"))