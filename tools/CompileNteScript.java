import java.nio.file.Files;
import java.nio.file.Path;
import vendor.cn.zbx1425.mtrsteamloco.org.mozilla.javascript.Context;

// Uses the exact JavaScript engine bundled in the released NTE 0.5.2 JAR.
class CompileNteScript {
    public static void main(String[] args) throws Exception {
        Context cx = Context.enter();
        try {
            cx.setLanguageVersion(Context.VERSION_ES6);
            for (String file : args) cx.compileString(Files.readString(Path.of(file)), file, 1, null);
            System.out.println("PASS: NTE 0.5.2 Rhino compiled " + args.length + " script(s)");
        } finally { Context.exit(); }
    }
}
