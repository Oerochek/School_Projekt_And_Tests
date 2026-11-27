void cube_func(int x, int y, int size1, int size2){
    rect(x, y, size1, size2);
}
void circle_func(int x, int y, int size){
    circle(x, y, size);
}
void setup(){
    size(1600, 800);
    background(255);
    cube_func(100, 100, 100, 100); // x, y, size1, size2
    circle_func(200, 200, 100); // x, y, size
}