(* Important thing about this example is that a value is referenced that is only defined later on in the code's text, because of the `let-rec-and` construct *)

let x =
  let rec f x = x + g x
  and g x = x + 1 in
  f 1
