String str = "KOMODO";
String kryptokey = "LO";
void setup(){
  char[] chars_from_str = str.toCharArray();
  char[] chars_from_kryptokey = kryptokey.toCharArray();
  int[] number_from_kryptokey = chars_from_kryptokey.toInt();
  for(int i = 0; i < chars_from_str.length; i++){
    int j = 0;
    if(i >= chars_from_kryptokey.length){
      j = 0;
    }
    chars_from_str[i] = (char)(chars_from_str[i] + chars_from_kryptokey[j]);
    j++;
  }
  println(chars_from_str);
}
