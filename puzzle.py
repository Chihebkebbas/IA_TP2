from logic import *
import argparse

AChevalier = Symbol("A est un chevalier")
AValet = Symbol("A est un valet")

BChevalier = Symbol("B est un chevalier")
BValet = Symbol("B est un valet")

CChevalier = Symbol("C est un chevalier")
CValet = Symbol("C est un valet")

# Énigme 0
# A dit "Je suis à la fois un chevalier et un valet."

knowledge0 = And(
    Or(AChevalier, AValet),
    Not(And(AChevalier, AValet)),

    # A dit: "Je suis à la fois un chevalier et un valet."
    Biconditional(AChevalier, And(AChevalier, AValet))
)

# Énigme 1
# A dit "Nous sommes tous les deux des valets."
# B ne dit rien.
knowledge1 = And(
    Or(AChevalier, AValet),
    Not(And(AChevalier, AValet)),
    Or(BChevalier, BValet),
    Not(And(BChevalier, BValet)),

    # A dit: "Nous sommes tous les deux des valets."
    Biconditional(AChevalier, And(AValet, BValet))

)

# Énigme 2
# A dit "Nous sommes du même type."
# B dit "Nous sommes d'un type différent."
knowledge2 = And(
    Or(AChevalier, AValet),
    Not(And(AChevalier, AValet)),
    Or(BChevalier, BValet),
    Not(And(BChevalier, BValet)),

    # A dit: "Nous sommes du même type"
    # Si A est chevalier (dit vrai) => ils sont du même type
    # Si A est valet (ment) => ils sont de types différents
    # Donc on suppose que A est un chevalier et il dit la vérité
    Biconditional(AChevalier, Or(And(AChevalier, BChevalier), And(AValet, BValet))),

    # B dit: "Nous sommes d'un type différent"
    # Si B est chevalier (dit vrai) => ils sont de types différents
    # Si B est valet (ment) => ils sont du même type
    # Donc on suppose que BB est un chevalier et il dit la vérité
    Biconditional(BChevalier, Or(And(AChevalier, BValet), And(AValet, BChevalier)))

)

# Énigme 3
# A dit parfois "Je suis un chevalier" ou "Je suis un valet.", mais on ne sait pas qui il est.
# B dit "A dit : 'Je suis un valet'."
# B dit "C est un valet."
# C dit "A est un chevalier."
knowledge3 = And(
    # Contraintes de base
    Or(AChevalier, AValet),
    Not(And(AChevalier, AValet)),
    Or(BChevalier, BValet),
    Not(And(BChevalier, BValet)),
    Or(CChevalier, CValet),
    Not(And(CChevalier, CValet)),

    # C'est impossible de dire que "je suis un valet",
    # A Chevalier et dit "Je suis un valet" donc il ment et A n'est pas un Chevalier
    # A Valet et dit "Je suis un valet" donc il dit la vérité et A n'est pas un Valet
    # Donc A n'as pas pu dire que il est un valet
    # Donc B ment => B est un valet

    BValet,
    Not(BChevalier),

    Biconditional(BChevalier, CValet),
    Biconditional(CChevalier, AChevalier)

)


def main(args):
    def check(knowledge, symbol, args):
        if args.r:
            return resolution_inference(knowledge, symbol)
        else:
            return model_check(knowledge, symbol)

    symbols = [AChevalier, AValet, BChevalier, BValet, CChevalier, CValet]
    puzzles = [
        ("Enigme 0", knowledge0),
        ("Enigme 1", knowledge1),
        ("Enigme 2", knowledge2),
        ("Enigme 3", knowledge3)
    ]
    for puzzle, knowledge in puzzles:
        print(puzzle)
        if len(knowledge.conjuncts) == 0:
            print("    Not yet implemented.")
        else:
            for symbol in symbols:
                if check(knowledge, symbol, args):
                    print(f"    {symbol}")


if __name__ == "__main__":
    
    parser = argparse.ArgumentParser(description='Search a solution for clue.')
    group = parser.add_mutually_exclusive_group()
    group.add_argument('-c','--model-check',
                        dest='d', action='store_true',
                        help="use model checking [default]")
    group.add_argument('-r','--resolution',
                        dest="r", action="store_true",
                        help="use resolution for inference")
    parser.set_defaults(type='d')
    args = parser.parse_args()
    main(args)
