import processing.embroider.*;

PEmbroiderGraphics E;
Table TABLE;
PImage central_park;
int SIZEX = 1360;
int SIZEY = 270;


void setup() {
  TABLE = loadTable("squirrels_final.csv", "header");
  central_park = loadImage("central_park.png");
  
  //println(TABLE.getRowCount() + " total rows in table");
  
  noLoop();
  pixelDensity(1);
  size(1370, 280);
  E = new PEmbroiderGraphics(this, width, height);
  
  E.setPath(sketchPath("water.dst"));
  E.setOutOfBoundsHandler(0);
  
  E.beginDraw();
  E.clear();
  
  E.setStitch(30, 50, 0.3);
  E.setRenderOrder(E.STROKE_OVER_FILL);
  E.hatchMode(E.CONCENTRIC);
  E.strokeWeight(10);
  
  draw();
  
  E.optimize();
  E.visualize(true, true, true);  // First value true makes colorized preview
  E.printStats();
  E.endDraw();
  save("squirrels.png");
}

void park() {
  E.fill(0, 0, 0);
  E.image(central_park, 0, 0);
  
  for (TableRow row : TABLE.rows()) {
    float gridX = row.getFloat("GridX") * SIZEX;
    float gridY = row.getFloat("GridY") * SIZEY;
    String squirrelColor = row.getString("Color");
    
    if (squirrelColor.equals("Black")) {
      E.fill(0, 0, 0);
      E.circle(gridX, gridY, 15);
    }
  }
  return;
}

void draw() {
  E.rectMode(CENTER);
  
  E.strokeSpacing(3);
  E.strokeWeight(2);
  E.strokeLocation(E.OUTSIDE);
  
  park();
  return;
}
