import org.mtr.mod.resource.DoorAnimationType;

// Run with the installed MTR JAR on the class path; use the engine's own curve.
class ProbeDoorMotion {
    public static void main(String[] args) {
        double xMultiplier = Double.parseDouble(args[0]);
        double zMultiplier = Double.parseDouble(args[1]);
        System.out.print("[");
        for (int i = 0; i <= 100; i++) {
            double t = i / 100.0;
            double x = DoorAnimationType.PLUG_SLOW.getDoorAnimationX(xMultiplier, false, t) / 16;
            double z = DoorAnimationType.PLUG_SLOW.getDoorAnimationZ(zMultiplier, false, t, true) / 16;
            if (i > 0) System.out.print(",");
            System.out.print("[" + t + "," + x + "," + z + "]");
        }
        System.out.println("]");
    }
}
