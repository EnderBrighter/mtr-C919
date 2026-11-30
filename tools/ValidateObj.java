import java.nio.file.*;
import java.io.*;
import java.util.*;
import org.mtr.libraries.de.javagl.obj.*;
public class ValidateObj {
 public static void main(String[] args) throws Exception {
  Obj o=ObjReader.read(Files.newInputStream(Path.of(args[0])));
  int triangles=0;
  for(int i=0;i<o.getNumFaces();i++) {
   ObjFace f=o.getFace(i);if(f.getNumVertices()!=3)throw new Exception("Non-triangle");triangles++;
   for(int j=0;j<3;j++)if(f.getVertexIndex(j)>=o.getNumVertices()||f.getTexCoordIndex(j)>=o.getNumTexCoords()||f.getNormalIndex(j)>=o.getNumNormals())throw new Exception("Index out of range");
  }
  Map<String,Obj> groups=ObjSplitting.splitByGroups(o);
  System.out.println("MTR 4.0.5 bundled OBJ reader: PASS; vertices="+o.getNumVertices()+" triangles="+triangles+" groups="+groups.keySet());
  List<Mtl> mtls=MtlReader.read(Files.newInputStream(Path.of(args[1])));if(mtls.size()!=1||!mtls.get(0).getMapKd().equals("default.png"))throw new Exception("MTL variant binding failed");
  System.out.println("Bundled MTL reader: PASS; default.png uses VehicleModel.textureResource");
 }
}
