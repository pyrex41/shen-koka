(target "sys.shen")

(insert-after bifrost-check-thaw thaw)
(define bifrost-check-thaw
  -> (= (let X 41 (thaw (freeze (+ X 1)))) 42))

(insert-after bifrost-check-map map)
(define bifrost-check-map
  -> (= (map (/. X (+ X 1)) [1 2]) [2 3]))

(insert-after (call if) bifrost-check-map)
(if (and (bifrost-check-thaw) (bifrost-check-map))
    (output "BIFROST-PASS shen-koka ~A~%" (version))
    (simple-error "shen-koka kernel contract failed"))
